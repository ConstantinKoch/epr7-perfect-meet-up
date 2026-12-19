# Das perfekte Meet-Up - EPR 7

## Github

Wenn du das Repo gerade im Browser siehst: Sollte sich oben rechts neben dem Text ein grüner
Button "Code <>" befinden.
Wenn du auf den klickst, hast du unter 'https' einen Link, den du kopieren kannst.

Gehe auf der Kommandozeile in den Ordner, in dem du das Projekt haben willst, und tipp dort:
`git clone <Link>`

Dann solltest du die Dateien auch lokal haben.

Wenn du dann im Ordner bist, kriegst du mit `git pull` den aktuellen Stand und kannst mit 
`git commit -m '<Kurze Nachricht, was du getan hast>'` und dann `git push` deinen aktuellen Stand
hochladen.

Bei Fragen, meld dich jederzeit. Ich weiß, dass ist am Anfang bisschen gruselig, aber die Basics
hat man schnell drin und dann wird es besser.

Welchen Code Editor benutzt du? Viele bieten da auch eine Oberfläche an, um das einfacher zu 
machen.
Ansonsten hat GitHub selbst glaub ich auch eine grafische Benutzeroberfläche, falls dir das damit
leichter fällt.

-----

Cheat Sheet Download von:
www.atlassian.com/git/tutorials/atlassian-git-cheatsheet

Und auch gleich noch eine Hilfe für die Linux/Bash:
cheatography.com/brice/cheat-sheets/linux-grundbefehle/

Aus Vorlesung 7: https://moodle.studiumdigitale.uni-frankfurt.de/moodle/pluginfile.php/1015028/mod_resource/content/1/GPR_7_git.pdf

## Dateien

Ich hab hier schonmal 4 Dateien angelegt.

- data_loader.py - Zum Einlesen der Daten (a)
- optimization.py - Optimierungsalgorithmen (d, e)
- geography.py - Entfernungs-/Zeitberechnung (b, c)
- visualization.py - KML-Ausgabe (f)
- main.py - Hauptprogramm (g)

Darf natürlich alles noch geändert werden, nur zur Orientierung.


# Dokumentation – Das perfekte Meet-up

## Programmübersicht

Das Programm dient dazu, einen geeigneten Treffpunkt für mehrere Studierende zu finden. Dabei werden sowohl die zeitliche Verfügbarkeit als auch die Entfernungen zwischen den Studierenden und den möglichen Treffpunkten berücksichtigt.

### Daten einlesen – Aufgabe a)

Die Funktion load_data() liest die Daten aus der CSV-Datei meetup.csv ein. Die einzelnen Werte werden durch Semikolons getrennt. Die Daten der Studierenden werden in einem Dictionary und die möglichen Treffpunkte in einer Liste von Tupeln gespeichert. Die Koordinaten werden in Float-Werte umgewandelt.

### Zeitfilter – Aufgabe c)

Die Funktion filter_by_time() ermittelt das gemeinsame Zeitfenster aller Studierenden. Dafür werden der späteste Startzeitpunkt und der früheste Endzeitpunkt bestimmt. Anschließend werden nur die Treffpunkte zurückgegeben, deren Öffnungszeiten sich mit diesem Zeitfenster überschneiden. Gibt es kein gemeinsames Zeitfenster, wird eine leere Liste zurückgegeben.

### Minimale Gesamtdistanz – Aufgabe d)

Die Funktion find_min_sum() berechnet für jeden möglichen Treffpunkt die Summe aller Entfernungen zu den Studierenden. Mithilfe von Schleifen werden die Kandidaten miteinander verglichen. Der Treffpunkt mit der kleinsten Gesamtdistanz wird zurückgegeben.

### Minimax-Optimierung – Aufgabe e)

Die Funktion find_optimal() minimiert die größte individuelle Anfahrtsdistanz. Dafür wird der Divide-and-Conquer-Ansatz verwendet. Die Kandidatenliste wird rekursiv in zwei Hälften geteilt. Anschließend werden die besten Kandidaten beider Hälften miteinander verglichen, bis der optimale Treffpunkt gefunden wird.

### Annahmen

* Die Eingabedaten liegen im vorgegebenen CSV-Format vor.
* Die Zeitangaben entsprechen dem Format HH:MM.
* Die Entfernungen werden als Luftlinie berechnet.
* Bei einer leeren Kandidatenliste geben beide Optimierungsfunktionen None zurück.
* Bei gleichen Optimierungswerten wird der zuerst auftretende Kandidat ausgewählt.
