<?php
// Entpackt das Wissenshof-Paket in diesen Ordner und räumt danach auf.
header('Content-Type: text/plain; charset=utf-8');
$alle = glob(__DIR__ . '/wissenshof_r*.zip');
natsort($alle);
$zip = $alle ? end($alle) : ''; // die höchste Nummer
if (!class_exists('ZipArchive')) exit('FEHLER: Dieser Server kann keine ZIP-Dateien entpacken.');
if (!is_file($zip)) exit('FEHLER: Keine wissenshof_r….zip liegt in diesem Ordner.');
$z = new ZipArchive();
if ($z->open($zip) !== true) exit('FEHLER: Die ZIP-Datei ist beschädigt. Bitte noch einmal hochladen.');
$n = $z->numFiles;
$ok = $z->extractTo(__DIR__);
$z->close();
if (!$ok) exit('FEHLER: Das Entpacken hat nicht geklappt.');
@unlink($zip);
@unlink(__FILE__);
echo "Fertig! $n Dateien entpackt. Die ZIP-Datei und dieses Hilfsprogramm sind wieder gelöscht.";
