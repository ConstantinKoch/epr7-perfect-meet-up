# Das perfekte Meet-Up – EPR 7

## Programmübersicht

Das Programm ermittelt einen geeigneten Treffpunkt für mehrere
Studierende unter Berücksichtigung ihrer zeitlichen Verfügbarkeit
und der Anfahrtsdistanzen.

### Daten einlesen – Aufgabe a)

`load_data()` liest eine durch Semikolons getrennte CSV-Datei ein
und speichert Studierende in einem Dictionary sowie Treffpunkte
in einer Liste von Tupeln. Koordinaten werden in Float-Werte
umgewandelt.

### Entfernungsberechnung – Aufgabe b)

`distance()` berechnet die Luftlinienentfernung mittels der
Haversine-Formel unter Berücksichtigung der Erdkrümmung.
Der angenommene Erdradius beträgt 6371 km.

### Zeitfilter – Aufgabe c)

`filter_by_time()` bestimmt das gemeinsame Zeitfenster anhand des
spätesten Starts und frühesten Endes aller Studierenden.
Zeitlich ungeeignete Treffpunkte werden ausgeschlossen.

### Minimale Gesamtdistanz – Aufgabe d)

`find_min_sum()` berechnet iterativ die Summe aller
Anfahrtsdistanzen und wählt den Kandidaten mit der geringsten
Gesamtdistanz.

### Minimax-Optimierung – Aufgabe e)

`find_optimal()` minimiert die größte individuelle Anfahrtsdistanz
mittels Divide and Conquer. Die Kandidatenliste wird rekursiv
halbiert und die jeweils besten Kandidaten werden verglichen.

### Visualisierung – Aufgabe f)

`export_kml()` erstellt eine XML-basierte KML-Datei mit blauen
Studierenden-Markern, einem roten MinSum-Marker, einem grünen
Minimax-Marker und Verbindungslinien zum Minimax-Treffpunkt.
Koordinaten werden als Längengrad, Breitengrad und Höhe gespeichert.

### Hauptprogramm – Aufgabe g)

`run_planner()` verbindet die Module und konvertiert die Daten
für die weitere Verarbeitung in Klassenobjekte. Die Ergebnisse
werden als KML-Datei exportiert und zusammen mit den
Optimierungswerten ausgegeben. Fehlt ein geeigneter Treffpunkt,
erscheint eine Fehlermeldung.

## Annahmen

- Vorgegebenes CSV-Format und Zeitangaben im Format HH:MM.
- Zeitfenster überschreiten nicht Mitternacht.
- Luftlinien statt tatsächlicher Verkehrswege.
- Leere Kandidatenlisten ergeben `None` bei der Optimierung.
- Bei Gleichstand wird der erste Kandidat gewählt.

## Ausführung

Start mit Python 3.12 oder neuer über `python main.py`.
Eingabe: `Beispiel_csv_kml/meetup.csv`.
Ausgabe: `result.kml` und Konsolenausgabe.
Keine zusätzlichen Bibliotheken erforderlich.
