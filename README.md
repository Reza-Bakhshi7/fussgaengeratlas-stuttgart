# Fußgängeratlas Stuttgart

**GIS-Atlas des Stuttgarter Fußwegenetzes: Steigung, Oberfläche, Schatten, Hitze, Wind, Lärm und Barrieren für 69.769 Wegabschnitte.**

[English version](README.en.md) · [Ergebnisse als Folien (PDF)](results/Fusswegenetz_Analyse_DE.pdf) · [Anwendung Sonnenpfad Stuttgart](https://sonnenpfad-stuttgart.de/)

![Anteil des Fußwegenetzes mit mehr als 6 % Steigung je Stadtbezirk](results/images/slope_share_by_district.jpg)

## Fragestellung

Wo erschweren Gelände, Belag, Hitze, Lärm und bauliche Barrieren das Gehen in Stuttgart, und welche Stadtbezirke sollten zuerst vor Ort geprüft werden? Der Atlas führt dafür offene Daten in einer Datenbank zusammen und wertet sie für alle 23 Stadtbezirke aus. Er entstand im Rahmen meiner Masterarbeit im Studiengang Sustainable Mobilities (M.Sc.) an der HfWU Nürtingen-Geislingen.

## Zentrale Ergebnisse

Bezugsnetz der Bezirksauswertung: 4.305,4 km.

| Thema | Ergebnis |
|---|---|
| Steigung | 678,5 km (15,8 %) sind steiler als 6 %. Den höchsten Anteil hat Hedelfingen mit 39,5 %. Zur Datenlücke siehe [Datenqualität](#datenqualität). |
| Sommerhitze | 63,9 % des Netzes liegen im Sommerszenario in der Klasse „sehr starke Wärmebelastung“. |
| Schatten | 61,3 % des Netzes haben im Sommerszenario weniger als 30 % Schatten. |
| Lärm | 817,6 km (19,0 %) des Netzes sind kartiert mit 65 dB(A) oder mehr belastet. |
| Oberfläche | Für 42,5 % des Netzes ist in OpenStreetMap kein Belag erfasst. |
| Prüfpriorität | Über 19 Kennzahlen aus 10 Themen steht Wangen auf Rang 1, vor Birkach und Ost. |

Die Rangliste ordnet, wo eine genauere Prüfung zuerst lohnt. Sie ist keine Note für die Qualität des Fußverkehrs.

| Steigung und Treppen im Netz | Sehr starke Wärmebelastung im Sommer |
|---|---|
| ![Netzkarte der Steigungen und Treppen](results/images/slope_and_stairs.jpg) | ![Anteil sehr starker Wärmebelastung je Stadtbezirk](results/images/heat_share_by_district.jpg) |

Alle Karten, Tabellen und Definitionen liegen in [results/](results/README.md).

## Vorgehen

1. **Daten zusammenführen:** Fußwegenetz und Infrastruktur aus OpenStreetMap, Höhen aus DGM1 und nDOM1 (LGL), Lärmkartierung der Stadt Stuttgart, Wind aus dem Klimaatlas BW (LUBW), Barrierefreiheitsdaten von MobiData BW.
2. **Attribute ableiten:** Längsneigung aus den Höhen der Endpunkte, Belagsklassen, Schatten und thermischer Komfort (UTCI) für je ein Sommer- und Winterszenario, relativer Windindex, Lärmklasse.
3. **Auswerten:** Längen, Anteile und Dichten je Stadtbezirk, danach Ränge und eine gemeinsame Prüfpriorität.
4. **Darstellen:** QGIS-Projekt mit 21 Layern in EPSG:25832, eigenen Stilen und Symbolen sowie 55 Ergebniskarten.

Methodische Entscheidungen und ihre Grenzen stehen in der [Methodenprüfung](methods/METHOD_REVIEW.md), die Felder im [Datenkatalog](Documentation/DATA_DICTIONARY.json).

## Datenqualität

Die Steigungswerte enthielten 138 Abschnitte über 60 %, im Extremfall 4.095 %. Die Ursache ist für die größten Werte geklärt:

- **Fehlende Höhenkacheln:** Drei 1-km-Kacheln am Stadtrand fehlen im verwendeten DGM1. Alle 103 Endpunkte darin erhielten die Höhe 0. Dadurch erscheinen 31 Abschnitte (6,2 km) extrem steil und 36 Abschnitte (3,3 km) fälschlich eben. Zusammen sind das 0,2 % der Netzlänge.
- **Kurze Abschnitte:** Die übrigen 107 Abschnitte über 60 % sind zusammen 0,57 km lang, 98 davon kürzer als 10 m. Hier wirkt sich jeder Höhensprung stark aus, zum Beispiel an Treppen, Mauern und Brücken. Einzeln geprüft sind sie nicht.

Ohne die betroffenen Abschnitte sinkt die Länge über 6 % von 678,5 auf 672,7 km. Obertürkheim und Süd tauschen dabei die Ränge 2 und 3. Die Daten dieser Ausgabe sind unverändert. Einzelheiten: [Steigungsanomalien](Documentation/SLOPE_ANOMALIES.md).

Außerdem gilt: Schatten und Hitze sind Modellwerte für feste Szenarien, der Windindex ist nicht kalibriert, und fehlende OSM-Angaben bedeuten nicht, dass ein Weg barrierefrei ist.

## In QGIS öffnen

1. Repository über **Code → Download ZIP** laden und entpacken oder klonen.
2. `python tools/restore_data.py` ausführen (Windows: `py tools/restore_data.py`). Das Skript setzt die Datenbank zusammen und prüft sie. Es braucht nur Python ab Version 3.8.
3. `Fussgaengeratlas_Stuttgart.qgz` öffnen. Der Ordner `Styling/` muss daneben liegen.

Das Projekt wurde mit QGIS 3.44.13 gespeichert. Die Hintergrundkarte benötigt Internet, alle übrigen Layer liegen lokal vor.

## Aufbau des Repositorys

| Ordner | Inhalt |
|---|---|
| `data/` | GeoPackage in komprimierten Teilen |
| `Styling/` | QGIS-Stile und Symbole |
| `results/` | Folien, Bezirksvergleich (Excel) und Karten |
| `Documentation/` | Hauptdokumentation (DE, EN), Datenkatalog, Layerliste, Prüfberichte |
| `methods/` | Beschreibung und Prüfung der Verfahren |
| `source_metadata/` | Nachweise zu Quellen und Lizenzen |
| `tools/` | Wiederherstellung und Prüfung der Daten |

## Autor, Lizenz und Zitierweise

Autor und Inhaber ist **Mohammadreza Bakhshi**. Die Entwicklung erfolgte mit punktueller Unterstützung aus dem MobiData-BW-Team während der Tätigkeit als Werkstudent.

Die Atlasdatenbank steht unter [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), die Ergebnisfolien stehen unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). © OpenStreetMap contributors. Weitere Quellen: LGL Baden-Württemberg, Landeshauptstadt Stuttgart, LUBW, BKG, MobiData BW / NVBW. Alle Pflichtangaben stehen in [SOURCES_AND_RIGHTS.md](SOURCES_AND_RIGHTS.md), die Lizenzübersicht in [LICENSE.md](LICENSE.md). Zitierangaben: [CITATION.cff](CITATION.cff). Datenstand: 15. September 2026, Ausgabe 2026-12-27.
