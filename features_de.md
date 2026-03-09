## FEATURES

**Vollständig konfigurierbar!**

LCD4Linux verwendet keine vordefinierte Anzeige, das Layout kann stattdessen individuell konfiguriert werden. Die Verwendung von Widgets ermöglicht eine volle Kontrolle über das Layout, aus diesem Grund ist LCD4Linux gänzlich unabhängig von der Display-Größe.

![](images/screen2.png)

---

**Verschiedene Arten von Balken**

Alle Balken können an jeder Stelle des Displays beginnen, alle verschiedenen Arten können gleichzeitig genutzt werden. Balken können linear oder logarithmisch sein.

![](images/bar-r.png) von links nach rechts\<br>
![](images/bar-l.png) von rechts nach links\<br>
![](images/bar-u.png) von unten nach oben\<br>
![](images/bar-d.png) von oben nach unten\<br>
![](images/bar-s.png) geteilte (duale) Balken\<br>
![](images/bar-h.png) Rahmen für horizontale Balken\<br>

---

**Icons, Animationen und Heartbeat!**

LCD4Linux kann benutzerdefinierte Icons anzeigen, und diese können sogar animiert sein! Damit kann ein individueller Heartbeat erzeugt werden.

![](images/icons2.gif)

Diese Beispiele sind keine Fälschung, sondern mit LCD4Linux unter Verwendung des Raster-Treibers erstellt. Genau das selbe kann jeder auf seinem Display sehen!

---

**Unterschiedliche Datenquellen:**

![](images/cpu.png) CPU-Auslastung: user (Benutzer), nice, system (System), busy (ausgelastet), idle (nicht ausgelastet)\<br>
![](images/memory.png) Speicher-Statistiken: total (gesamt), used (benutzt), free (frei), available (verfügbar), shared (gemeinsam benutzt), buffers (Buffer), cached (gecached)\<br>
![](images/disk.png) Platten-Statistiken: gelesene/geschriebene Blöcke oder Bytes\<br>
![](images/net.png) Netzwerk-Statistiken (LAN und PPP): empfangene/gesendete Pakete oder Bytes\<br>
![](images/isdn.png) ISDN-Statistiken: empfangene/gesendete Bytes; ISDN-Verbindung aktiv (sehr nützlich bei Anschluß an ein LED mit GPO!)\<br>
![](images/temperature.png) Temperaturen: Bis zu 9 Temperatur-Sensoren können angezeigt werden. Um die Temperatur auslesen zu können wird das [lm_sensors-Paket](http://www2.lm-sensors.nu/~lm78/) benötigt.\<br>

---

**Weitere Datenquellen: (sorry, dazu gibt es noch keine Grafiken :-) **

- APM: Akku-Ladezustand in Prozent, Status und Haltezeit
- PPP: gelesene und geschriebene Bytes (nützlich für xDSL-Verbindungen!)
- DVB (Digital Video Broadcast, z.B. eine digitale Satelliten-Empfangskarte): Signalstärke und Störabstand
- Mail und News: lokale, POP- und IMAP-Mailboxen, ungelesene Newsbeiträge über NNTP
- Seti@home: % fertiggestellt, benötigte CPU-Zeit
- WIFI: Verbindung, Signal-Pegel, Rauschen
- MySQL: Statistiken über eine MySQL-Datenbank
- XMMS: Informationen vom XMMS-Player
- die Ausgabe externer Befehle kann angezeigt werden

---

**Mehrere Displays**

Man kann bis zu vier HD44780-Displays an einen 8-Draht-Bus anschliessen, mit mehreren "Enable"-Signalen (alles auf einem Parallelport!). So hat man ein grosses Display und kann jedes einzeln ansteuern ;)

---

**Evaluator**

LCD4Linux benutzt ein [Ausdrucks-Evaluierungs-Subsystem](Evaluator.md), welches mathematische und Zeichenketten-Ausdrücke verarbeiten kann. Nahezu alles in LCD4Linux passiert den Evaluator, deshalb können Ausdrücke fast überall verwendet werden, um Informationen mit maximaler Flexibilität für die Anzeige zu sammeln und vorzubereiten!

---

**Plugins**

Der Evaluator kann ganz einfach durch [Plugins](Plugins.md) erweitert werden, welche zusätzliche Funktionen zur Verwendung in Ausdrücken zur Verfügung stellen. Alle coolen Features, die von modernen Displays geboten werden (Temperatur auslesen, Lüfterdrehzahl-Anzeige, Lüfterkontrolle, ...) werden als Plugins implementiert und LCD4Linux bietet daher Zugriff auf diesen ganzen Geek-Kram!

---
