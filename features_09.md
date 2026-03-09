# FEATURES (LCD4Linux-0.9)

## fully configurable!

LCD4Linux does not use predefined screens, you can individually design the layout instead. The use of special sequences ('tokens') gives you full control of the layout, and therefore lcd4linux is completely independant from the display size.

![](images/screen-ani.gif)
```
*** %o %r ***
%p CPU  %r RAM
Load %l1 $r10l1
Busy %cb%% $r10cb
```

![](images/screen2.png)
```
Load %l1 %r10cs+cb
Disk %dm $R10dr+dw
Net  %nm $R10nr+nw
ISDN $im $r10ii+io
```

---

## virtual rows with scrolling!

From version 0.9.9 on LCD4Linux can control virtual rows, which means you can specify more rows than your display has, and scroll line by line or page by page.

---

## different kinds of bar graphs

All bars can start anywhere on the display, all types may be used simultaneously. Bars can be linear or logarithmic.

![](images/bar-r.png) headed right

![](images/bar-l.png) headed left

![](images/bar-u.png) bottom-up

![](images/bar-d.png) top-down

![](images/bar-s.png) dual (split) bars

---

## icons, animations and heartbeat!

From version 0.9.11 on LCD4Linux can display user-defined icons, and these icons can even be animated! You can use them to create your own cool heartbeat.

![](images/icons2.gif)

These examples are not a fake, but created with lcd4linux and the raster driver. You can see exactly the same on your display!

---

## different data sources:

![](images/cpu.png) CPU utilisation: user, nice, system, busy, idle

![](images/memory.png) Memoy statistics: total, used, free, avaolable, shared, buffers, cached

![](images/disk.png) Disk statistics: read/written blocks or bytes

![](images/net.png) Network statistics (LAN and PPP): packets or bytes received/transmitted

![](images/isdn.png) ISDN statistics: bytes in/out; ISDN connected (very useful if connected to a LED with a GPO!)

![](images/temperature.png) Temperatures: Up to 9 temperature sensors can be displayed. You will need the [lm_sensors](http://www2.lm-sensors.nu/~lm78/) package to read out the temperatures.

---

## more data sources: (sorry, no pictures now :-)

- APM: battery percentage, status and duration

- PPP: bytes read and written (useful for xDSL connections!)

- DVB (Digital Video Broadcast, i.e. a digital satellite receiver card): Signal Strength and Signal/Noise Ratio

- Mail and News: local, POP and IMAP mailboxes, unread news messages from NNTP

- Seti@home: % completed, CPU time needed

- WIFI: link, signal level, noise

- Plugins: the output of up to 9 external commands can be displayed

---

## KDE integration:

![](images/lcd4kde.png)
A small lcd4linux-window can swallow on the K Panel!

---
