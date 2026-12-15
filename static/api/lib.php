<?php
/**
 * Adindra Office – fungsi bersama untuk integrasi pembayaran Mayar.
 * File ini tidak diakses langsung (diblokir oleh .htaccess).
 *
 * Konfigurasi rahasia (API key, dsb.) TIDAK disimpan di website/GitHub, melainkan di file
 * di luar public_html:  /home/USER_CPANEL/adindra-config/mayar.php
 * (lihat contoh di PANDUAN-PEMBAYARAN).
 */

if (!defined('ADINDRA_API')) { http_response_code(403); exit; }

if (!function_exists('mb_substr')) {
    function mb_substr($s, $start, $len = null) { return $len === null ? substr($s, $start) : substr($s, $start, $len); }
    function mb_strlen($s) { return strlen($s); }
}

function adindra_config()
{
    static $cfg = null;
    if ($cfg !== null) return $cfg;
    $paths = array();
    if (getenv('ADINDRA_CONFIG')) $paths[] = getenv('ADINDRA_CONFIG');
    $docroot = isset($_SERVER['DOCUMENT_ROOT']) ? rtrim($_SERVER['DOCUMENT_ROOT'], '/') : dirname(__DIR__);
    $paths[] = dirname($docroot) . '/adindra-config/mayar.php';
    $paths[] = dirname(dirname(__DIR__)) . '/adindra-config/mayar.php';
    foreach ($paths as $p) {
        if (is_file($p)) {
            $c = include $p;
            if (is_array($c)) {
                $c['_path'] = $p;
                $cfg = $c;
                return $cfg;
            }
        }
    }
    $cfg = array();
    return $cfg;
}

function cfg($key, $default = null)
{
    $c = adindra_config();
    return (isset($c[$key]) && $c[$key] !== '') ? $c[$key] : $default;
}

function api_base()
{
    if (cfg('api_base')) return rtrim(cfg('api_base'), '/');
    return cfg('mode', 'sandbox') === 'production' ? 'https://api.mayar.id' : 'https://api.mayar.io';
}

function data_dir($sub = '')
{
    $base = cfg('data_dir');
    if (!$base) $base = dirname(cfg('_path', __FILE__)) . '/data';
    $dir = rtrim($base, '/') . ($sub ? '/' . $sub : '');
    if (!is_dir($dir)) @mkdir($dir, 0750, true);
    return $dir;
}

function json_out($code, $data)
{
    http_response_code($code);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

function log_line($file, $msg)
{
    @file_put_contents(data_dir('logs') . '/' . $file, '[' . date('c') . '] ' . $msg . "\n", FILE_APPEND | LOCK_EX);
}

function mayar_request($method, $path, $body = null)
{
    $ch = curl_init(api_base() . $path);
    $headers = array('Authorization: Bearer ' . cfg('api_key'), 'Accept: application/json');
    if ($body !== null) {
        $headers[] = 'Content-Type: application/json';
        curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($body, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES));
    }
    curl_setopt_array($ch, array(
        CURLOPT_CUSTOMREQUEST => $method,
        CURLOPT_HTTPHEADER => $headers,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 10,
        CURLOPT_TIMEOUT => 25,
    ));
    $raw = curl_exec($ch);
    $err = curl_error($ch);
    $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    $json = $raw !== false ? json_decode($raw, true) : null;
    return array('http' => $code, 'json' => is_array($json) ? $json : null, 'error' => $err, 'raw' => $raw);
}

function load_catalog()
{
    $f = __DIR__ . '/catalog.json';
    $d = is_file($f) ? json_decode(file_get_contents($f), true) : null;
    return is_array($d) ? $d : array('items' => array());
}

function order_path($orderId)
{
    if (!preg_match('/^ADO-\d{8}-[A-Z0-9]{6}$/', $orderId)) return null;
    return data_dir('orders') . '/' . $orderId . '.json';
}

function save_order($order)
{
    $p = order_path($order['order_id']);
    file_put_contents($p, json_encode($order, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES), LOCK_EX);
}

function find_order($candidates)
{
    $candidates = array_filter(array_map('strval', $candidates));
    if (!$candidates) return null;
    foreach ($candidates as $c) {
        $p = order_path($c);
        if ($p && is_file($p)) return json_decode(file_get_contents($p), true);
    }
    foreach (glob(data_dir('orders') . '/ADO-*.json') as $f) {
        $o = json_decode(file_get_contents($f), true);
        if (!is_array($o)) continue;
        foreach (array('invoice_id', 'transaction_id') as $k) {
            if (!empty($o[$k]) && in_array($o[$k], $candidates, true)) return $o;
        }
    }
    return null;
}

function rupiah($n)
{
    return 'Rp' . number_format((float) $n, 0, ',', '.');
}

function send_mail($to, $subject, $body)
{
    if (!$to) return false;
    $from = cfg('from_email', 'admin@adindraoffice.id');
    $headers = 'From: Adindra Office <' . $from . ">\r\n"
        . 'Reply-To: ' . cfg('admin_email', $from) . "\r\n"
        . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\n";
    $ok = @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers, '-f' . $from);
    log_line('mail.log', ($ok ? 'OK ' : 'GAGAL ') . $to . ' | ' . $subject);
    return $ok;
}

function order_summary($o)
{
    $lines = array(
        'No. Pesanan : ' . $o['order_id'],
        'Layanan     : ' . $o['product_name'],
        'Jumlah      : ' . $o['qty'] . ' ' . $o['unit'],
        'Tanggal     : ' . $o['tanggal'] . ($o['jam'] ? ' pukul ' . $o['jam'] : ''),
        'Total       : ' . rupiah($o['total']),
        '',
        'Nama        : ' . $o['customer']['name'],
        'Perusahaan  : ' . ($o['customer']['company'] ?: '-'),
        'Email       : ' . $o['customer']['email'],
        'WhatsApp    : ' . $o['customer']['mobile'],
        'Catatan     : ' . ($o['notes'] ?: '-'),
    );
    return implode("\n", $lines);
}
