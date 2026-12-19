# Das perfekte Meet-Up - EPR 7

## Programmübersicht

Das Programm dient dazu, einen geeigneten Treffpunkt für mehrere Studierende zu finden. Dabei werden sowohl die zeitliche Verfügbarkeit als auch die Entfernungen zwischen den Studierenden und den möglichen Treffpunkten berücksichtigt.

### Daten einlesen – Aufgabe a)

Die Funktion load_data() liest die Daten aus der CSV-Datei meetup.csv ein. Die einzelnen Werte werden durch Semikolons getrennt. Die Daten der Studierenden werden in einem Dictionary und die möglichen Treffpunkte in einer Liste von Tupeln gespeichert. Die Koordinaten werden in Float-Werte umgewandelt.

### Entfernungsberechnung – Aufgabe b)

Die Funktion distance() berechnet die Luftlinienentfernung zwischen zwei geografischen Koordinaten mithilfe der Haversine-Formel. Dabei werden die Koordinaten zunächst vom Gradmaß ins Bogenmaß umgerechnet. Im Gegensatz zur euklidischen Distanz berücksichtigt die Formel die Erdkrümmung. Für die Erde wird ein Radius von 6371 km angenommen. Das Ergebnis wird in Kilometern zurückgegeben.

### Zeitfilter – Aufgabe c)

Die Funktion filter_by_time() ermittelt das gemeinsame Zeitfenster aller Studierenden. Dafür werden der späteste Startzeitpunkt und der früheste Endzeitpunkt bestimmt. Anschließend werden nur die Treffpunkte zurückgegeben, deren Öffnungszeiten sich mit diesem Zeitfenster überschneiden. Gibt es kein gemeinsames Zeitfenster, wird eine leere Liste zurückgegeben.

### Minimale Gesamtdistanz – Aufgabe d)

Die Funktion find_min_sum() berechnet für jeden möglichen Treffpunkt die Summe aller Entfernungen zu den Studierenden. Mithilfe von Schleifen werden die Kandidaten miteinander verglichen. Der Treffpunkt mit der kleinsten Gesamtdistanz wird zurückgegeben.

### Minimax-Optimierung – Aufgabe e)

Die Funktion find_optimal() minimiert die größte individuelle Anfahrtsdistanz. Dafür wird der Divide-and-Conquer-Ansatz verwendet. Die Kandidatenliste wird rekursiv in zwei Hälften geteilt. Anschließend werden die besten Kandidaten beider Hälften miteinander verglichen, bis der optimale Treffpunkt gefunden wird.

### Visualisierung – Aufgabe f)

Die Funktion export_kml() stellt die Ergebnisse in einer KML-Datei dar. Die Standorte der Studierenden werden durch blaue Marker dargestellt. Der Treffpunkt mit der minimalen Gesamtdistanz wird rot und der Minimax-Treffpunkt grün dargestellt. Zusätzlich werden Verbindungslinien zwischen dem Minimax-Treffpunkt und den Standorten aller Studierenden erzeugt.

KML verwendet eine XML-basierte Struktur und erwartet geografische Koordinaten in der Reihenfolge Längengrad, Breitengrad und Höhe.

### Hauptprogramm – Aufgabe g)

Die Funktion run_planner() verbindet die einzelnen Programmmodule. Zunächst werden die Eingabedaten eingelesen und zeitlich ungeeignete Treffpunkte herausgefiltert. Anschließend werden mithilfe der beiden Optimierungsalgorithmen die besten Treffpunkte bestimmt.

Für die weitere Verarbeitung werden die Daten in Objekte der Klassen Student und Candidate umgewandelt. Die Ergebnisse werden als KML-Datei exportiert und zusammen mit den jeweiligen Optimierungswerten in der Konsole ausgegeben. Falls kein geeigneter Treffpunkt verfügbar ist, wird eine entsprechende Fehlermeldung ausgegeben.

## Annahmen

* Die Eingabedaten liegen im vorgegebenen CSV-Format vor.
* Die Zeitangaben entsprechen dem Format HH:MM.
* Zeitfenster liegen innerhalb desselben Tages und überschreiten nicht Mitternacht.
* Die dargestellten Verbindungslinien entsprechen Luftlinien und nicht tatsächlichen Verkehrswegen.
* Bei einer leeren Kandidatenliste geben beide Optimierungsfunktionen None zurück.
* Bei gleichen Optimierungswerten wird der zuerst auftretende Kandidat ausgewählt.

## Ausführung

Das Programm wird mit Python 3.12 oder neuer über `python main.py` gestartet. Als Eingabedatei wird
`Beispiel_csv_kml/meetup.csv` verwendet. Bei erfolgreicher Berechnung wird die Datei `result.kml`
im Programmverzeichnis erzeugt, welche in einem KML-kompatiblen Kartenprogramm geöffnet werden
kann.