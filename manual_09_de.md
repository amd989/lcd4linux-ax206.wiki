## VERWENDUNG

Ausgabe der Versionsnummer und eines kurzen Hilfetextes:

```
lcd4linux -h
```

Anzeige aller verfügbaren Treiber:

```
lcd4linux -l
```

Starten mit '**lcd4linux**'.

Optionen:

```
lcd4linux [[:-c|key=val]] [[:-F]] [[:-f|config-file]] [[:-o|output]] [[:-q]] [[:-v]]
```

- Einträge der Konfigurationsdatei überschreiben mit '**-c key=val**' (Schlüssel und Wert angeben)\<br>
- Nicht als Dienst starten mit '**-F**'\<br>
- Konfiguration aus 'config-file' holen, statt aus /etc/lcd4linux.conf: '**-f config-file**'\<br>
- Bild in Datei schreiben (nur Raster-Treiber): '**-o output**'\<br>
- Begrüßungstext unterdrücken mit '**-q**'\<br>
- Ausgabe von Debug-Informationen mit '**-v**'\<br>
- Ausgabe von mehr Debug-Informationen mit '**-vv**'\<br>
- zusätzliche Debug-Informationen (Socket Traffic) mit '**-vvv**'\<br>

---

## DIAGNOSE

Wenn lcd4linux im Vordergrund läuft, schreibt es abhängig vom Level nach stdout oder stderr. Der Text-Treiber hat ein eigenes Diagnose-Fenster.\<br>
Wenn es im Hintergrund gestartet wird (Standardverhalten), benutzt lcd4linux den Syslog-Dienst zum Loggen. Facility ist USER, Levels sind ERR, INFO und DEBUG.

---

## UNTERSTÜTZTE DISPLAYS

Informationen zu unterstützten Displays und deren Konfiguration sind auf der [Displays-Seite](Displays.md) zu finden.

---

## KONFIGURATION

Die Konfigurationsdatei (standardmäßig **/etc/lcd4linux.conf**) hat ein sehr einfaches Format: Jede Zeile besteht aus einem Schlüssel und einem Wert, getrennt durch "Whitespaces" (das sind Leerzeichen oder Tabulatoren). Werte können Whitespaces enthalten, und sie können in einfachen oder doppelten Anführungszeichen eingeschlossen sein. Ein Schlüssel darf keine Whitespaces enthalten. Schlüssel sind NICHT case-sensitive (Groß- und Kleinschreibung spielt keine Rolle). Die Reihenfolge spielt keine Rolle. Leere Zeilen und Text in einer Zeile nach dem Zeichen '#' werden ignoriert. Soll das Zeichen '#' in einem Wert verwendet werden (z.B. für X11-Farben), muss es durch einen vorangestellten Backslash maskiert werden.

Aus Sicherheitsgründen (die Konfiguration kann Benutzernamen/Passwörter für Mail-Zugänge enthalten) muss die Konfigurationsdatei folgende Voraussetzungen erfüllen:

- die Datei ist eine herkömmliche Datei (oder /dev/null)
- der Besitzer (owner) ist der Besitzer des Programms
- die Datei ist der Gruppe (group) nicht zugänglich
- die Datei ist keinem anderen (other) zugänglich

Wenn lcd4linux als root gestartet wird, müssen die Rechte auf /etc/lcd4linux.conf folgendermaßen gesetzt sein:

```
chmod 600
chown root.root
```

Die Konfigurationsdatei enthält Informationen zu den verschiedenen Modulen von lcd4linux:

**Allgemeine Optionen:**

 **Quiet:** Unterdrückt den Begrüßungstext (entspricht der Kommandozeilen-Option '-q')\<br>
Standard: 0

**Timing Optionen:**

bis Version 0.9.10 wurde das Timing durch folgende Einträge kontrolliert:

 **tick:** Zeit in Millisekunden zwischen Balken-Updates\<br>
 **tack:** Zeit in Millisekunden zwischen Text-Updates\<br>
 (Text kann weniger oft als Balken aktualisiert werden, damit eine gleichmäßige Balken-Anzeige und lesbarer Text erhalten wird)\<br>
 **tau:** Zeit-Konstante (in Millisekunden) für Dämpfungs-Funktionen (noch ungenutzt)\<br>

ab Version 0.9.11 sind diese Einstellungen obsolet und wurden durch die folgenden Einträge ersetzt:

 **Tick.Text:** Zeit in Millisekunden zwischen Text-Updates (Standard: 500 msec)\<br>
 (Text kann weniger oft als Balken aktualisiert werden, damit eine gleichmäßige Balken-Anzeige und lesbarer Text erhalten wird).\<br>
 **Tick.bar:** Zeit in Millisekunden zwischen Balken-Updates (Standard: 100 msec)\<br>
 **Tick.icon:** Zeit in Millisekunden zwischen Icon-Updates (Standard: 100 msec)\<br>
 (speziell animierte Icons können öfter als Text oder Balken aktualisiert werden, um  eine gleichmäßige Anzeige zu erhalten).\<br>
 Hinweis: ein Icon-Update erfordert kein Einlesen von Daten und konsumiert deshalb nicht viel CPU-Zeit).\<br>
 **Tick.gpo:** Zeit in Millisekunden zwischen GPO-Updates (Standard: 100 msec)\<br>

**Datenspezifische Optionen:**

 **overload:** Systemlast -Schwellwert (Load Average) und Balken-Skalierung.\<br>
 Das Zeichen %L (unten zu sehen) zeigt ein '!' statt eines Leerzeichens, wenn die aktuelle Systemlast diesen Wert überschreitet.\<br>
 Last-Balken werden durch diesen Wert skaliert (load=overload ergibt 100%)\<br>
 **battwarning:** [nicht dokumentiert](noch.md) (Standard: 10)\<br>
 **!SetiDir:** Verzeichnis, in dem Seti@home seine Datenfiles speichert\<br>
 **Wifi.interface:** Interface für Datensammlung (Standard: "wlan0")\<br>

**Temperatur-Sensoren:**

 **sensor1:** Pfad zum ersten Temperatur-File (z.B. /proc/sys/dev/sensors/w83781d-isa-0290/temp1)\<br>
 Es ist wichtig den isa-Sensor zu benutzen, weil die i2c-Sensoren sehr langsam sind! \<br>
 **sensor1_min:** Temperatur bei der der entsprechende Balken beginnt\<br>
 **sensor1_max:** Temperatur bei der der Balken endet\<br>
 **sensor1_factor:** , **sensor1_offset:** Formel zur Berechnung der tatsächlichen Temperatur: *display_value=raw_value*factor+offset*\<br>
 Die Werte können in der Datei sensors.conf nachgeschlagen werden! \<br>
 **sensor[:2..9](2..9.md)_min, _max, _factor, _offset:** Einträge für den 2. bis 9. Temperatur-Sensor\<br>

**Plugins:**

 **x1:** Auszuführendes Kommando, PATH=/usr/local/bin:/usr/bin:/bin, $X1...$X8 ist das Ergebnis von Kommando 1..8 in der Umgebung\<br>
 **Tick_x1:** Verzögerung in Ticks (überschreibt delay_x)\<br>
 **Delay_x1:** Verzögerung in Sekunden (Standard: 1)\<br>
 **Max_x1:** Maximalwert für Balken (Standard: 100)\<br>
 **Min_x1:** Minimalwert für Balken (Standard: 0)\<br>
 **x2..9: Tick_x2..9, Delays_x2..9, Max_x2..9, Min_x2..9:** Einträge für Plugins 2..9\<br>

**Mail/News:**

 **Mailbox1:** Die Zeichenkette kann eine einfache mbox-Datei oder ein pop3/imap4/nntp Server-String in folgendem Format sein:\<br>
 *pop3:[:user[:pass](user[_pass.md)@]machine[::port](port.md)*\<br>
 *imap4:[:user[:pass](user[_pass.md)@]machine[::port](port.md)[::dir](dir.md)*\<br>
 *nntp:[:user[:pass](user[_pass.md)@]machine[::port](port.md)[::dir](dir.md)*\<br>
 Port hat standardmäßig den Wert 110 bzw. 143.\<br>
 Wird kein Verzeichnis (/dir) angegeben, wird INBOX verwendet.\<br>
 Wird ein Verzeichnis für nntp angegeben, muss es einen gültigen Namen mit '.' als Element-Trennzeichen besitzen.\<br>
 Wird kein Verzeichnis für nntp angegeben, werden alle ungelesenen Nachrichten abonnierter Gruppen aus Newsrc herangezogen.\<br>
 **Delay_e1:** Verzögerung in Sekunden für die Abfrage von Postfach 1 (Standard: 5)\<br>
 **Mailbox2..9, Delay_e2..9:** Einträge für die Postfächer 2..9\<br>
 **Newsrc:** Pfad/Name der .newsrc-Datei, welche die abonnierten Newsgruppen enthält.\<br>
 Hinweis: die Autorisierung bei Newsservern ist ungetestet.\<br>
 Hinweis: Benutzername und Passwort dürfen mit der obigen Syntax kein '/' enthalten.\<br>

**Treiberspezifische Optionen:**

 **Display:** der Name des Display-Treibers\<br>

Jeder Treiber hat seine eigenen Konfigurations-Optionen (z.B. 'Port', 'Speed', ...)\<br>
Auf der [Displays-Seite](Displays.md) können Informationen zu unterstützten Displays und deren Konfiguration nachgeschlagen werden.

**Display Optionen:**

 **row1:** in Zeile 1 anzuzeigender Text\<br>
 **row[:2..max](2..max.md):** in weiteren Zeilen anzuzeigender Text\<br>

Der anzuzeigende Text kann bestimmte Anweisungen enthalten, welche durch entsprechende Werte ersetzt werden bzw. Balken oder Icons erzeugen:

 **\nnn** schreibt das ASCII-Zeichen nnn (oktal)\<br>
 **%token** wird ersetzt durch den Wert von token\<br>
 **%%** schreibt das Zeichen '%'\<br>
 **%$** schreibt das Zeichen '$'\<br>
 **%&** schreibt das Zeichen '&'\<br>

 **$<direction><length><token>[:+<token>](+<token>.md)** erzeugt einen Balken mit der angegebenen Richtung und Länge (in Zeichen) und dem Wert von token.\<br>
 Wenn der Treiber Doppelbalken unterstützt, kann man den zweiten Wert mit '+token' angeben.\<br>
direction kann 'l' (links), 'r' (rechts), 'u' (auf) oder 'd' (ab) sein.\<br>
 Wird die Richtung in Großbuchstaben angegeben, wird ein logarithmischer Balken erzeugt.\<br>
 Hinweis: der von einem Balken benutzte Platz wächst unabhängig von der Richtung immer von links nach rechts oder von oben nach unten! \<br>

 **$t<height><token>,<width>** erzeugt einen Zeitabfolge-Balken.\<br>
 Die Daten werden wie '$u' angezeigt, aber nach jeder Sekunde um 1 Pixel nach links verschoben.\<br>
 Zurzeit unterstützen nur auf dem Pixel-Treiber basierende Displays diesen Balken-Typ.\<br>

 **&<num>** zeichnet das Icon num auf diese Position.\<br>
Informationen zur Definition von Icons folgen weiter unten...\<br>

**Icons:**

Seit Version 0.9.11 kann lcd4linux Icons anzeigen und diese sogar animieren. Wenn Du einen 'Heartbeat' möchtest, ist es das, was Du gesucht hast! \<br>
Die Icon-Definition besteht aus zwei Teilen: Die Anzahl der Icons, welche verwendet werden sollen, und einem Bitmap für jedes Icon:

 **Icons:** Anzahl der Icons\<br>
 Es ist zu beachten, dass jedes hier reservierte Icon nicht länger für Balken zur Verfügung steht! \<br>
 Nachdem die meisten Displays nur 8 benutzerdefinierte Zeichen besitzen und ein Doppelbalken mindestens 5 davon benötigt, sollten nicht mehr als 3 Icons gleichzeitig mit Balken verwendet werden...\<br>
 **Icon<num>.Bitmap<row>:** Bitmap-Zeile row für Icon num\<br>

Das sieht sehr kompliziert aus. Hier kommt die Erklärung mit einigen Beispielen:

```
Icon1.Bitmap1 .....
Icon1.Bitmap2 .*.*.
Icon1.Bitmap3 *****
Icon1.Bitmap4 *****
Icon1.Bitmap5 .***.
Icon1.Bitmap6 .***.
Icon1.Bitmap7 ..*..
Icon1.Bitmap8 .....
```

Wir definieren das Bitmap eines einfachen, nicht animierten Icons (Herz). Gewöhnlich hat das Icon dieselbe Größe wie ein Zeichen, hier 5 Spalten und 8 Zeilen. Das Bitmap wird mit zwei Zeichen definiert, einem '.' (Punk t) für 'Pixel nicht gesetzt' und einem '*' (Stern) für 'Pixel gesetzt'.

Nun zu animierten Icons:

```
Icon2.Bitmap1 .....|.....
Icon2.Bitmap2 .*.*.|.*.*.
Icon2.Bitmap3 *****|*.*.*
Icon2.Bitmap4 *****|*...*
Icon2.Bitmap5 .***.|.*.*.
Icon2.Bitmap6 .***.|.*.*.
Icon2.Bitmap7 ..*..|..*..
Icon2.Bitmap8 .....|.....
```

So einfach ist das! Lediglich das zweite Bitmap mit dem Zeichen '|' (Pipe) anhängen, und das war's! lcd4linux durchläuft automatisch alle Bitmaps.

Die Animation kann aus einer beliebigen Anzahl von Bitmaps bestehen:

```
Icon3.Bitmap1 .....|.....|.....|.....|..*..|.....|.....|.....
Icon3.Bitmap2 .....|.....|.....|..*..|.*.*.|..*..|.....|.....
Icon3.Bitmap3 .....|.....|..*..|.*.*.|*...*|.*.*.|..*..|.....
Icon3.Bitmap4 .....|..*..|.*.*.|*...*|.....|*...*|.*.*.|..*..
Icon3.Bitmap5 .....|.....|..*..|.*.*.|*...*|.*.*.|..*..|.....
Icon3.Bitmap6 .....|.....|.....|..*..|.*.*.|..*..|.....|.....
Icon3.Bitmap7 .....|.....|.....|.....|..*..|.....|.....|.....
Icon3.Bitmap8 .....|.....|.....|.....|.....|.....|.....|.....
```

**Virtuelle Zeilen:**

 **Rows:** Anzahl der zu benutzenden Zeilen (kann größer als die Zeilenanzahl des Displays sein)\<br>
 **Scroll:** Anzahl der Zeilen, durch die gescrollt werden sollen\<br>
 **Turn:** Anzahl der Millisekunden zwischen Scrolling-Events\<br>

**General Purpose Outputs (Allgemeine Ausgänge):**

 **GPOs:** Anzahl der zu benutzenden Ausgänge\<br>
 **GPO1:** für GPO 1 zu verwendendes Token\<br>
 Das Token sollte einen numerischen Wert zurückgeben.\<br>
 Wenn dieser Wert größer als Null ist, wird die Ausgabe eingeschaltet, sonst ausgeschaltet.\<br>
 **GPO[:2..max](2..max.md):** für andere GPOs zu verwendendes Token\<br>

**Token:**

 **o** Name des Betriebssystems ('Linux')\<br>
 **v** Betriebssystem-Version ('2.0.38')\<br>
 **p** Prozessor ('i686')\<br>
 **r** Gesamtsumme des installierten Speichers (MB)\<br>
 **mt** Gesamtsumme von /proc/meminfo (kB)\<br>
 **mu** used memory = benutzter Speicher (kB)\<br>
 **mf** free memory = freier Speicher (kB)\<br>
 **ms** shared memory = gemeinsam benutzer Speicher (kB)\<br>
 **mb** Buffer (kB)\<br>
 **mc** Seiten-Cache (kB)\<br>
 **ma** Applikations-Speicher (kB) = used - buffer - cache\<br>
 **l1** Systemlast für die vergangene Minute\<br>
 **l2** Systemlast für die vergangenen 5 Minuten\<br>
 **l3** Systemlast für die vergangenen 15 Minuten\<br>
 **L** '!' wenn Last-Durchschnitt > Overload (aus der Konfigurationsdatei)\<br>
 **cu** Prozentsatz der CPU im User Mode\<br>
 **cn** Prozentsatz der CPU mit Niced Tasks\<br>
 **cs** Prozentsatz der CPU im System Mode\<br>
 **cb** Prozentsatz der CPU ausgelastet (=100-idle)\<br>
 **ci** Prozentsatz der CPU nicht ausgelastet (idle)\<br>
 **dr** gelesene Festplatten-Blöcke\<br>
 **dw** geschriebene Festplatten-Blöcke\<br>
 **dt** Festplatten-Blöche gesamt (read+write)\<br>
 **dm** Festplatten-Blöcke maximal (read, write)\<br>
 **nr** Netzwerk-Bytes empfangen\<br>
 **nw** Netzwerk-Bytes gesendet\<br>
 **nt** Netzwerk-Bytes gesamt (=empfangen+gesendet)\<br>
 **nm** Netzwerk-Bytes maximal (empfangen, gesendet)\<br>
 **ii** ISDN-Bytes empfangen\<br>
 **io** ISDN-Bytes gesendet\<br>
 **it** ISDN-Bytes gesamt (=empfangen+gesendet)\<br>
 **im** ISDN-Bytes maximal (empfangen, gesendet)\<br>
 **ic** ISDN verbunden (0=offline, 1=online)\<br>
 **ti** PPP-Bytes empfangen\<br>
 **to** PPP-Bytes gesendet\<br>
 **tt** PPP-Bytes gesamt (=empfangen+gesendet)\<br>
 **tm** PPP-Bytes maximal (empfangen, gesendet)\<br>
 **s1** Temperatur von Sensor 1\<br>
 **s2** Temperatur von Sensor 2 (geht bis s9)\<br>
 **bp** Akku-Ladezustand in Prozent (APM)\<br>
 **bs** Akku-Status ('=' = online, '+' = laden, '-' entladen)\<br>
 **bd** Akku-Haltezeit in s{Sekunden}, m{Minuten}, h{Stunden} oder d{Tagen}\<br>
 **hc** Seti@home % fertig gestellt\<br>
 **ht** Seti@home auf Workunit verwendete Zeit\<br>
 **wl** WIFI Link\<br>
 **ws** WIFI Signal Level\<br>
 **wn** WIFI Rauschen (noise)\<br>
 **e*** Nachrichten in Postfach 1-9, gesamte Nachrichten\<br>
 **u*** Nachrichten in Postfach 1-9, ungelesene Nachrichten\<br>
 **x*** Ausgabe von Kommando 1-9\<br>

Für Beispiele zu allen Optionen und deren Verwendung bitte die Datei [lcd4linux.conf.sample](Sample_09.md) heranziehen.

---
