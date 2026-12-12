# Weltmodell

**Wie können wir ein gutes Leben führen?**

Daniel möchte dazu [Infrastruktur für das gute Leben](modell/infrastruktur.json) bereitstellen.

Was ist jetzt wichtig, und was könnte meinen Blick darauf verstellen?

[Wahrnehmung](modell/wahrnehmung.json) hält Daniels Antwort und ihre Herkunft fest.
[Signal und Deutung](modell/signal.json) ist ein erster Vorschlag, wie sich
diese Frage auf andere Ebenen übertragen lässt. Die Verweise haben einen
Grund und dürfen in beide Richtungen führen.

## Eine Fahrt, drei Bücher

Die folgenden Szenen sind erfunden. Sie testen die Übertragung eines Gedankens
auf die drei Perspektiven von Eudaimonica. Die Manuskripte bleiben eigenständig.

| Buchprobe | Was entgeht dem Blick? |
| --- | --- |
| [Play](eudaimonica/play.md) | Die eigene Müdigkeit, wenn ich unbedingt fertig werden will |
| [Multiplayer](eudaimonica/multiplayer.md) | Die Menschen, die der letzte Bus verpasst |
| [Worldbuilding](eudaimonica/worldbuilding.md) | Die Bedingungen, unter denen die Lösung einer anderen Stadt funktioniert |

Die [Zuordnung](eudaimonica/zuordnung.json) nennt je Buch Kapitel, verwendete
IDs, zusätzliche Annahme, Gegenprobe und redaktionellen Vorschlag. Die
Buchtexte sind kreative Anwendungen. Sie belegen keine Modellaussage.

## Nutzung

Python 3 ohne Zusatzpakete. Aus dem Stamm dieses Repositories ausführen.

```sh
python3 kontext.py
python3 kontext.py wahrnehmung
python3 kontext.py --buch multiplayer
python3 kontext.py --check
python3 kontext.py --quellen
```

Der Einzelabruf lädt nur den gewünschten Baustein und die Buchzuordnung.
Der Buchabruf liefert die Arbeitsgrundlage für das jeweilige Kapitel.
Die Prüfung mit `--quellen` benötigt die lokalen Nachbarn `../blog` und
`../d15r`. Sie prüft Pfade und Überschriften. Ob ein Schluss inhaltlich
trägt, ist eine eigene Frage.

## Aussagen und Änderungen

Eine stabile ID pro Datei. `position` paraphrasiert Daniel. `deutung` benennt
eine Interpretation und deren Quellen. `offen` bewahrt ungeklärte Fragen.
Gesprächsangaben beschreiben die Herkunft ohne private Transkripte.
Ein neues Medium referenziert IDs und verwaltet seine eigene Darstellung.
Bei einer Korrektur lässt sich über `verwendet_in` prüfen, welche Buchproben
neu gelesen werden sollten. Git erhält ältere Stände. Hinweise zur Pflege
stehen in [AGENTS.md](AGENTS.md).

[Werkübersicht und Themen über alle drei Kategorien](eudaimonica/werke.md)

## Lesepfade durch das Weltmodell

[Eudaimonia](modell/eudaimonia.json) ist der Einstieg zur Leitfrage.
Die [neun Lesepfade](eudaimonica/lesepfade.json) sind Arbeitshypothesen für
bestehende Werke. Auch eine noch fast leere Datei wie Let's Play hat einen
möglichen Denkweg. Die Zuordnung sagt nichts über den Fertigstellungsgrad.

- `python3 kontext.py --werk meta` lädt die Bausteine für das gesamte Werk.
- `python3 kontext.py --buch play` bleibt auf die konkrete Busprobe beschränkt.
- `python3 kontext.py passung` zeigt auch die zugehörigen Lesepfade.

## Drei Spannungen, die offenbleiben

1. **Was muss sich lohnen?** Der Kirschbaum von 2022 lädt dazu ein, sogar
   Reste als Nahrung zu sehen. Die freie Energie von 2026 darf ungenutzt
   bleiben. Wann kippt die Freude an Kreisläufen in eine Pflicht zur
   Verwertung? [Natur](modell/natur.json) · [Kapazität](modell/kapazitaet.json)
2. **Was kann wegfallen?** Automatisierung kann Zeit für Begegnungen
   freigeben. Manchmal ist das gemeinsame Erledigen selbst die Begegnung.
   [Gestaltung](modell/gestaltung.json) · [Beziehung](modell/beziehung.json)
3. **Wer kann gehen?** Die Gruppe kann ohne ihren Gründer auskommen und
   Mitglieder trotzdem abhängig machen. Was kostet es die Einzelnen, einen
   anderen Weg zu wählen? [Infrastruktur](modell/infrastruktur.json) ·
   [Macht](modell/macht.json)

Die Bausteine mit `deutung` halten Lesarten der Texte fest. Nur vorhandene
`position`-Felder geben ausdrückliche Aussagen aus dem Gespräch wieder.
Die Auswahl eines Textes als Quelle bestätigt weder eine Biografie noch
eine wissenschaftliche Behauptung.
