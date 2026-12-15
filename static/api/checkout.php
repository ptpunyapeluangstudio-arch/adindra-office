<?php
/**
 * POST /api/checkout.php
 * Membuat pesanan + invoice Mayar, lalu mengembalikan link halaman pembayaran.
 * Harga SELALU dihitung di server dari catalog.json (bukan dari browser).
 */
define('ADINDRA_API', 1);
require __DIR__ . '/lib.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') json_out(405, array('ok' => false, 'message' => 'Metode tidak diizinkan.'));
if (!cfg('api_key')) json_out(503, array('ok' => false, 'fallback' => true, 'message' => 'Pembayaran online belum diaktifkan.'));

$in = json_decode(file_get_contents('php://input'), true);
if (!is_array($in)) json_out(400, array('ok' => false, 'message' => 'Data tidak valid.'));

// Honeypot anti-bot: kolom tersembunyi harus kosong
if (!empty($in['website'])) json_out(400, array('ok' => false, 'message' => 'Data tidak valid.'));

// Batas 5 pesanan per IP per 10 menit
$ip = isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : 'x';
$rl = data_dir('ratelimit') . '/' . sha1($ip) . '.json';
$hits = is_file($rl) ? json_decode(file_get_contents($rl), true) : array();
$hits = array_values(array_filter(is_array($hits) ? $hits : array(), function ($t) { return $t > time() - 600; }));
if (count($hits) >= 5) json_out(429, array('ok' => false, 'message' => 'Terlalu banyak percobaan. Silakan coba lagi dalam beberapa menit atau hubungi kami via WhatsApp.'));
$hits[] = time();
file_put_contents($rl, json_encode($hits), LOCK_EX);

function s($v, $max) { return mb_substr(trim(strip_tags((string) $v)), 0, $max); }

$catalog = load_catalog();
$item = null;
foreach ($catalog['items'] as $it) if ($it['id'] === (isset($in['produk']) ? $in['produk'] : '')) $item = $it;
if (!$item) json_out(400, array('ok' => false, 'message' => 'Layanan tidak ditemukan.'));
if (empty($item['bayar_online']) || $item['price'] === null || (int) $item['price'] <= 0) {
    json_out(409, array('ok' => false, 'fallback' => true, 'message' => 'Layanan ini dipesan melalui WhatsApp.'));
}

$qty = (int) (isset($in['qty']) ? $in['qty'] : 0);
$max = max(1, (int) $item['max']);
$name = s(isset($in['nama']) ? $in['nama'] : '', 100);
$email = s(isset($in['email']) ? $in['email'] : '', 120);
$wa = preg_replace('/\D+/', '', (string) (isset($in['wa']) ? $in['wa'] : ''));
if (strpos($wa, '62') === 0) $wa = '0' . substr($wa, 2);
$tanggal = (string) (isset($in['tanggal']) ? $in['tanggal'] : '');
$jam = (string) (isset($in['jam']) ? $in['jam'] : '');
$errors = array();
if ($qty < 1 || $qty > $max) $errors[] = 'Jumlah harus 1–' . $max . '.';
if (mb_strlen($name) < 2) $errors[] = 'Nama wajib diisi.';
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) $errors[] = 'Email tidak valid.';
if (!preg_match('/^0\d{8,13}$/', $wa)) $errors[] = 'Nomor WhatsApp tidak valid.';
if (!preg_match('/^\d{4}-\d{2}-\d{2}$/', $tanggal) || $tanggal < date('Y-m-d')) $errors[] = 'Tanggal tidak valid.';
if ($jam !== '' && !preg_match('/^\d{2}:\d{2}$/', $jam)) $errors[] = 'Jam tidak valid.';
if (empty($in['setuju'])) $errors[] = 'Anda harus menyetujui Syarat & Ketentuan dan Kebijakan Refund.';
if ($errors) json_out(422, array('ok' => false, 'message' => implode(' ', $errors)));

$orderId = 'ADO-' . date('Ymd') . '-' . strtoupper(substr(bin2hex(random_bytes(4)), 0, 6));
$order = array(
    'order_id' => $orderId,
    'status' => 'pending',
    'created_at' => date('c'),
    'product_id' => $item['id'],
    'product_name' => $item['name'],
    'unit' => $item['unit'],
    'qty' => $qty,
    'price' => (int) $item['price'],
    'total' => (int) $item['price'] * $qty,
    'tanggal' => $tanggal,
    'jam' => $jam,
    'notes' => s(isset($in['catatan']) ? $in['catatan'] : '', 500),
    'customer' => array(
        'name' => $name,
        'company' => s(isset($in['perusahaan']) ? $in['perusahaan'] : '', 120),
        'email' => $email,
        'mobile' => $wa,
    ),
);

$detail = $item['name'] . ' (' . $qty . ' ' . $item['unit'] . ', mulai ' . $tanggal . ($jam ? ' ' . $jam : '') . ')';
$res = mayar_request('POST', '/hl/v2/invoices/create', array(
    'name' => $name,
    'email' => $email,
    'mobile' => $wa,
    'description' => 'Pesanan ' . $orderId . ' – Adindra Office',
    'expiredAt' => gmdate('Y-m-d\TH:i:s.000\Z', time() + 3600 * (int) cfg('invoice_expiry_hours', 24)),
    'items' => array(array('quantity' => $qty, 'rate' => (int) $item['price'], 'description' => $detail)),
    'extraData' => array('orderId' => $orderId),
));

$data = ($res['json'] && isset($res['json']['data'])) ? $res['json']['data'] : null;
if ($res['http'] !== 200 || !$data || empty($data['link'])) {
    log_line('checkout.log', 'GAGAL ' . $orderId . ' http=' . $res['http'] . ' err=' . $res['error'] . ' body=' . substr((string) $res['raw'], 0, 500));
    json_out(502, array('ok' => false, 'fallback' => true, 'order_id' => $orderId,
        'message' => 'Halaman pembayaran sedang tidak dapat dibuat. Silakan kirim pesanan via WhatsApp, tim kami akan mengirimkan tautan pembayaran.'));
}

$order['invoice_id'] = isset($data['id']) ? $data['id'] : '';
$order['transaction_id'] = isset($data['transactionId']) ? $data['transactionId'] : '';
$order['payment_link'] = $data['link'];
save_order($order);
log_line('checkout.log', 'OK ' . $orderId . ' invoice=' . $order['invoice_id'] . ' total=' . $order['total']);

send_mail(cfg('admin_email'), '[Pesanan baru – menunggu pembayaran] ' . $orderId,
    "Ada pesanan baru dari website (BELUM dibayar):\n\n" . order_summary($order) . "\n\nLink pembayaran: " . $order['payment_link'] . "\n");

json_out(200, array('ok' => true, 'order_id' => $orderId, 'link' => $order['payment_link'], 'total' => $order['total']));
