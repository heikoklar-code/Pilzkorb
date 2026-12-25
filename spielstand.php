<?php
// Wissenshof: Spielstand auf mehreren Geraeten. Keine Namen, keine E-Mail, keine IP-Adressen.
// Gespeichert wird unter dem Hash des Codes im Ordner spielstaende/ (von aussen gesperrt).
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
function raus($d, $s = 200) { http_response_code($s); echo json_encode($d); exit; }
$typ = isset($_SERVER['CONTENT_TYPE']) ? $_SERVER['CONTENT_TYPE'] : '';
if ($_SERVER['REQUEST_METHOD'] !== 'POST' || stripos($typ, 'application/json') !== 0) raus(['f' => 'nur post'], 405);
$roh = file_get_contents('php://input', false, null, 0, 400001);
if (strlen($roh) > 400000) raus(['f' => 'zu gross'], 413);
$q = json_decode($roh, true);
$daten = json_decode($roh); // als Objekt, damit leere {} beim Speichern nicht zu [] werden
$daten = isset($daten->d) ? $daten->d : null;
$code = isset($q['c']) && is_string($q['c']) ? $q['c'] : '';
if (!preg_match('/^[A-Z0-9]{12,40}$/', $code)) raus(['f' => 'code'], 400);
$a = isset($q['a']) ? $q['a'] : '';

$dir = __DIR__ . '/spielstaende';
if (!is_dir($dir) && !@mkdir($dir, 0700)) raus(['f' => 'ordner'], 500);
if (!is_file("$dir/.htaccess")) file_put_contents("$dir/.htaccess", "Require all denied\n");
$sperre = fopen("$dir/sperre.lock", 'c'); flock($sperre, LOCK_EX);
$datei = "$dir/" . hash('sha256', $code) . '.php';
$KOPF = "<?php exit; ?>\n";
function schreibe($datei, $KOPF, $d) {
  if (file_put_contents("$datei.neu", $KOPF . json_encode($d)) === false || !rename("$datei.neu", $datei)) raus(['f' => 'schreiben'], 500);
}
$alt = is_file($datei) ? json_decode(substr(file_get_contents($datei), strlen($KOPF))) : null;

if ($a === 'neu') {
  if ($alt) raus(['f' => 'vergeben'], 409);
  $alle = glob("$dir/*.php");
  // Staende, die ueber 400 Tage nicht benutzt wurden, loeschen; hoechstens 200 neue am Tag, 5000 gesamt
  $heute = 0; $n = 0;
  foreach ($alle as $f) { if (filemtime($f) < time() - 400 * 86400) { unlink($f); continue; } $n++; }
  $z = "$dir/neu-" . date('Y-m-d') . '.txt';
  foreach (glob("$dir/neu-*.txt") as $f) if ($f !== $z) unlink($f);
  $heute = is_file($z) ? (int)file_get_contents($z) : 0;
  if ($heute >= 200 || $n >= 5000) raus(['f' => 'voll'], 429);
  if (!isset($q['d']) || !is_array($q['d'])) raus(['f' => 'daten'], 400);
  file_put_contents($z, $heute + 1);
  schreibe($datei, $KOPF, ['rev' => 1, 'd' => $daten]);
  raus(['rev' => 1]);
}
if (!$alt) { flock($sperre, LOCK_UN); sleep(1); raus(['f' => 'unbekannt'], 404); }
if ($a === 'holen') {
  touch($datei);
  if (isset($q['rev']) && $q['rev'] === $alt->rev) raus(['rev' => $alt->rev]);
  raus($alt);
}
if ($a === 'speichern') {
  if (!isset($q['d']) || !is_array($q['d'])) raus(['f' => 'daten'], 400);
  if (!isset($q['rev']) || $q['rev'] !== $alt->rev) raus(['f' => 'neuer', 'rev' => $alt->rev], 409);
  schreibe($datei, $KOPF, ['rev' => $alt->rev + 1, 'd' => $daten]);
  raus(['rev' => $alt->rev + 1]);
}
if ($a === 'loeschen') { unlink($datei); raus(['ok' => 1]); }
raus(['f' => 'unbekannt'], 400);
