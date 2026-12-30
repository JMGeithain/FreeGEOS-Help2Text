# Help2Text für FreeGEOS

Macht aus einer fertigen PC/GEOS-Hilfedatei oder einem Buch für den Book Reader
wieder ein GeoWrite-Dokument, das sich bearbeiten, drucken und in eine
Hilfedatei umwandeln lässt.

![Help2Text](bilder/programm.png)
![Ergebnis in GeoWrite](bilder/geowrite.png)

Erhalten bleiben Text, Schriften, Farben, Absatzformate, Bilder, Kontexte und
Verweise, auch die auf andere Hilfedateien. Jedes Thema steht auf einer eigenen
Seite, das Inhaltsverzeichnis (TOC) vorn.

## Installation

`fertig/HELP2T.GEO` in den Ordner `WORLD` kopieren. GeoWrite muss installiert
sein, denn es übernimmt den Text und speichert das Dokument. `HELP2TEC.GEO` ist
die Fehlerprüf-Version für ein EC-System.

Die Hilfe `fertig/H2THILFE.000` gehört nach `USERDATA\HELP`. Sie erscheint mit
dem Fragezeichen in der Titelleiste.

![Hilfe](bilder/hilfe.png)

## Bedienung

1. Links die Hilfe oder das Buch anklicken. Die Knöpfe *Hilfen* und *Bücher*
   springen nach `USERDATA\HELP` und `USERDATA\BOOKS`.
2. Rechts den Ordner öffnen, in dem das Dokument landen soll (Vorgabe: `DOCUMENT`).
3. *Umwandeln* drücken. Ein Doppelklick auf die Hilfedatei macht dasselbe.

Das Dokument bleibt in GeoWrite offen.

**Seiten:** GeoWrite macht aus jeder Seite ein Hilfethema und übernimmt nur
Seiten, die mit einem Kontext beginnen. Themen, die über eine Seite hinausgehen,
würden abgeschnitten. *automatisch* nimmt deshalb 45 Zoll lange Seiten, sobald
ein Thema lang ist, sonst A4. Zum Ausdrucken ist *A4* die bessere Wahl.

## Wieder eine Hilfedatei daraus machen

1. In der `GEOS.INI` im Abschnitt `[configure]` eintragen: `helpEditor = true`
2. In GeoWrite: *Options → Change Program Level → Fine Tune → Help Editor*
   (im deutschen GeoWrite über das Menü *Optionen*)
3. Text ändern, dann *Help Editor → Generate Help File*

Die neue Hilfedatei heißt wie das Dokument und ersetzt eine gleichnamige in
`USERDATA\HELP` – vorher eine Kopie des Originals anlegen.

## Grenzen

- Kontexte ohne eigene Seite, die auch kein Verweis benutzt, gehen verloren.
- Druckformate (Stylesheets) stehen nicht in Hilfedateien; die Formatierung
  selbst bleibt erhalten.
- Aus dem Dokument eines Buchs macht GeoWrite eine Hilfe, kein Buch.
- Hilfen von Condo Studio werden nicht unterstützt.
- Zeigen mehrere Namen auf dasselbe Thema, bleibt beim erneuten Erzeugen nur
  der erste erhalten; Verweise über die anderen gehen dann ins Leere.

## Neu in 1.3

- Liest auch Bücher für den Book Reader (Kennung `cntf`). Idee und Code dafür
  stammen von Nico (nschulux).
- Die linke Liste zeigt nur Hilfen und Bücher, dazu Knöpfe für beide Ordner.
- Entpackt die Themen selbst. Zuvor kam bei knappem Speicher manchmal die
  falsche Meldung, die Datei sei beschädigt.
- Zeichenformate, die eine Datei als gelöscht führt, aber noch benutzt, bleiben
  erhalten.

## Neu in 1.2

- Liest auch Hilfedateien mit alten Einträgen, etwa die des deutschen GeoWrite.
- Unlesbare Themen werden ausgelassen und gemeldet, der Rest bleibt erhalten.
- Fehlt im Text der Name eines Themas, wird er ergänzt. Sonst nähme GeoWrite die
  Seite nicht in eine neue Hilfe auf.
- Lange Seiten auch bei Themen mit vielen kurzen Zeilen oder großen Bildern.
- Abschnittsumbrüche in einer Hilfe lassen GeoWrite nicht mehr hängen.
- GeoWrite fragt beim Schließen nicht mehr, ob gespeichert werden soll.

## Quelltext

| Datei | Modul | Inhalt |
|---|---|---|
| `help2t.goc` | Hauptprogramm, UI | Fenster, Texte, Nachrichten – hier anfangen |
| `h2lesen.goh` | Read | Hilfedatei lesen; oben ist das Format beschrieben |
| `h2entp.goh` | Unpack | gepackte Themen entpacken |
| `h2schr.goh` | Transfer | Themen zu einem Text zusammensetzen (Transfer-Item) |
| `h2geow.goh` | Write | Übergabe an GeoWrite über IACP |
| `DocMsg/` | DocMsg | eine Nachricht in Assembler, die GOC nicht aufnehmen kann |

Namen und Kommentare folgen dem GEOS-Handbuch (*Concepts*, 4.2.3 Naming
Conventions). Funktionen beginnen mit dem Namen ihres Moduls. Über jeder
Funktion und Nachricht stehen Beschreibung, Parameter und Rückgabe.

Übersetzen mit dem FreeGEOS-SDK: Ordner `Help2Text` nach `Appl` kopieren, dann
darin `mkmf`, `pmake depend` und `pmake` aufrufen.

## Die Hilfe ändern

`hilfe/H2TQUELL.000` ist das GeoWrite-Dokument „Help2Text Hilfe“ mit allen
Kontexten und Verweisen. Oder ohne GeoWrite aus der Textdatei:

```
python3 tools/hilfe.py hilfe/help2text.txt "Help2Text Hilfe" H2THILFE.000
```

Das Skript baut auch Hilfen für andere Programme; die einfachen Regeln für den
Text stehen am Anfang der Datei.

## Bauen

```
copy Help2Text %LOCAL_ROOT%\Appl\Help2Text
cd %LOCAL_ROOT%\Appl\Help2Text
mkmf
pmake depend
pmake help2tec.geo
pmake help2t.geo
```

Das Symbol erzeugt `tools/make_icon.py` (braucht Pillow).

Kennung `H2TX`, Hersteller-ID 16506.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
