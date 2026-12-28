<?php
// Wissenshof: Besucherzaehler. Zaehlt nur Aufrufe (heute und insgesamt).
// Keine IP-Adressen, keine Namen, keine Cookies. Stand liegt in zaehler/ (von aussen gesperrt).
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
function raus($d, $s = 200) { http_response_code($s); echo json_encode($d); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') raus(['f' => 'nur post'], 405);

$dir = __DIR__ . '/zaehler';
if (!is_dir($dir) && !@mkdir($dir, 0700)) raus(['f' => 'ordner'], 500);
if (!is_file("$dir/.htaccess")) file_put_contents("$dir/.htaccess", "Require all denied\n");
$sperre = fopen("$dir/sperre.lock", 'c'); flock($sperre, LOCK_EX);
$datei = "$dir/stand.php";
$KOPF = "<?php exit; ?>\n";
$s = is_file($datei) ? json_decode(substr(file_get_contents($datei), strlen($KOPF)), true) : null;
// Eine unlesbare Datei nicht mit Null ueberschreiben
if (is_file($datei) && !isset($s['gesamt'])) raus(['f' => 'lesen'], 500);
$tag = (new DateTime('now', new DateTimeZone('Europe/Berlin')))->format('Y-m-d');
$heute = isset($s['tag']) && $s['tag'] === $tag ? $s['heute'] + 1 : 1;
$s = ['tag' => $tag, 'heute' => $heute, 'gesamt' => (isset($s['gesamt']) ? $s['gesamt'] : 0) + 1];
if (file_put_contents("$datei.neu", $KOPF . json_encode($s)) === false || !rename("$datei.neu", $datei)) raus(['f' => 'schreiben'], 500);
raus(['heute' => $s['heute'], 'gesamt' => $s['gesamt']]);
