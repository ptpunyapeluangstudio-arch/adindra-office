<?php
/**
 * POST /api/webhook.php?key=WEBHOOK_KEY
 * Menerima notifikasi dari Mayar. Status lunas TIDAK dipercaya dari isi webhook,
 * melainkan dicek ulang langsung ke API Mayar sebelum pesanan ditandai LUNAS.
 */
define('ADINDRA_API', 1);
require __DIR__ . '/lib.php';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') json_out(405, array('ok' => false));
$key = isset($_GET['key']) ? (string) $_GET['key'] : '';
if (!cfg('webhook_key') || !hash_equals((string) cfg('webhook_key'), $key)) json_out(403, array('ok' => false));

$raw = file_get_contents('php://input');
log_line('webhook.log', 'MASUK ' . substr($raw, 0, 2000));
$p = json_decode($raw, true);
if (!is_array($p)) json_out(400, array('ok' => false));

$event = '';
foreach (array('event', 'type', 'event.received') as $k) if (!empty($p[$k]) && is_string($p[$k])) { $event = $p[$k]; break; }
if ($event !== 'payment.received') json_out(200, array('ok' => true, 'ignored' => $event));

$d = isset($p['data']) && is_array($p['data']) ? $p['data'] : array();
$cands = array();
foreach (array('id', 'transactionId', 'transaction_id', 'paymentLinkId', 'paymentLinkTransactionId', 'productId', 'invoiceId') as $k) {
    if (!empty($d[$k]) && is_string($d[$k])) $cands[] = $d[$k];
}
foreach (array('extraData', 'extra_data') as $k) {
    if (!empty($d[$k]) && is_array($d[$k]) && !empty($d[$k]['orderId'])) array_unshift($cands, $d[$k]['orderId']);
}
if (preg_match('/ADO-\d{8}-[A-Z0-9]{6}/', $raw, $m)) array_unshift($cands, $m[0]);

$order = find_order($cands);
if (!$order) {
    log_line('webhook.log', 'TIDAK COCOK dengan pesanan mana pun: ' . implode(',', $cands));
    json_out(200, array('ok' => true, 'matched' => false));
}
if ($order['status'] === 'paid') json_out(200, array('ok' => true, 'already' => true));

// Verifikasi langsung ke Mayar
$res = mayar_request('GET', '/hl/v2/invoices/' . rawurlencode($order['invoice_id']));
$inv = ($res['json'] && isset($res['json']['data'])) ? $res['json']['data'] : null;
$status = $inv && isset($inv['status']) ? strtolower($inv['status']) : '';
$amount = $inv && isset($inv['amount']) ? (int) $inv['amount'] : -1;
if ($res['http'] !== 200 || $status !== 'paid' || $amount < $order['total']) {
    log_line('webhook.log', 'VERIFIKASI GAGAL ' . $order['order_id'] . ' http=' . $res['http'] . ' status=' . $status . ' amount=' . $amount);
    json_out(200, array('ok' => true, 'verified' => false));
}

$order['status'] = 'paid';
$order['paid_at'] = date('c');
save_order($order);
log_line('webhook.log', 'LUNAS ' . $order['order_id'] . ' ' . $order['total']);

$sum = order_summary($order);
send_mail(cfg('admin_email'), '[LUNAS] ' . $order['order_id'] . ' – ' . $order['product_name'],
    "Pembayaran sudah DITERIMA dan terverifikasi di Mayar.\n\n" . $sum . "\n\nSegera konfirmasi & aktivasi layanan ke pelanggan.\n");
send_mail($order['customer']['email'], 'Pembayaran diterima – ' . $order['order_id'] . ' – Adindra Office',
    'Halo ' . $order['customer']['name'] . ",\n\nTerima kasih, pembayaran Anda sudah kami terima.\n\n" . $sum
    . "\n\nTim Adindra Office akan menghubungi Anda melalui WhatsApp/email dalam 1x24 jam kerja untuk konfirmasi dan aktivasi layanan."
    . "\nUntuk Virtual Office, mohon siapkan KTP penanggung jawab, NPWP, dan akta/SK (badan usaha).\n\nSalam,\nAdindra Office\n"
    . cfg('admin_email', '') . "\n");

json_out(200, array('ok' => true, 'paid' => true));
