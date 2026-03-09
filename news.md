# NEWS

---

## 2009-01-11 LCD4Linux-0.11.0 soon to be released

Due to being very busy with building a house for my family, there's been few progress with lcd4linux in the last year. The last release was 0.10.0-RC2, a release candidate, but as its more than a year old, and ther were a lot of enhancements in the meantime, I decided to skip 0.10.0 completely and release 0.11.0

These are the major changes since 0.10.0:

- new drivers: [CwLinux](CwLinux.md) CW12832, [:PHAnderson](PHAnderson.md) serial-to-HD44780 adapter boards, [ULA200](ULA_200.md), [4D Systems](D4D.md) serial displays, [:IRLCD](IRLCD.md), [picoLCD Graphic](picoLCD.md), [:st2205](st2205.md), [:Pertelian](Pertelian.md)
- new plugins: [netinfo](plugin_netinfo.md), [netdev](plugin_netdev.md), [w1retap](plugin_w1retap.md), [hddtemp](plugin_hddtemp.md), [strftime_tz](plugin_time.md), [FIFO](plugin_fifo.md), [asterisk](plugin_asterisk.md), [button_exec](plugin_button_exec.md), [gps](plugin_gps.md)
- [:Evaluator](Evaluator.md) enhancements: string relational operators (eq, ne, gt, ge, lt, le), short circuit evaluation
- other enhancements: update charset for [:Crystalfontz](Crystalfontz.md) Model 632 and 634, keypad support for lcm162, pingpong scrolling, automatic marquee scrolling, buttons for [:X11](X11.md) driver, major [MPD](plugin_mpd.md) enhancements

Have fun!

---

## 2007-04-30 LCD4Linux-0.10.1-RC2 released

Today I put together the second Release Cadidate of LCD4Linux-0.10.1. You can download it [here](Download.md). If you are using Subversion, you can use the branch *0.10.1*.

There are only few changes since 0.10.1-RC1:

- [:widget_bar](widget_bar.md) nasty typo fixed
- compilation with kernel 2.6.21 fixed
- [:plugin_mpd](plugin_mpd.md) new functions and some fixes
- [:CwLinux](CwLinux.md) keypad and firmware support
- [:plugin_proc_stat](plugin_proc_stat.md) new subfields iowait, irq and softirq for Kernel 2.6 added
- [:plugin_file](plugin_file.md) bug with empty files fixed
- [:Crystalfontz](Crystalfontz.md) keypad support for 631 fixed
- [:picoLCD](picoLCD.md) linker error fixed
- [:plugin_imon](plugin_imon.md) new functions imon::quantity and imon::status
- compiler warnings on x86_64 fixed
- [:plugin_string](plugin_string.md) strstr() and substr() added.

Any feedback on this release candidate is welcome!

---

## 2007-02-24 LCD4Linux-0.10.1-RC1 released

Thanks to Martin Hejl (who kicked me in the ass) I put together the first Release Cadidate of LCD4Linux-0.10.1. You can download it [here](Download.md). If you are using Subversion, a branch called *0.10.1* has been created.

Here's a short (and probably incomplete) list of changes since 0.10.0:

- [GPO](widget_gpo.md)'s are back!
- new drivers: [:WincorNixdorf](WincorNixdorf.md), [:LPH7508](LPH7508.md), [Crystalfontz CF635](Crystalfontz.md), [LUIse](LUI.md), [:LCD2USB](LCD2USB.md), [:LEDMatrix](LEDMatrix.md), [:USBHUB](USBHUB.md), [Logitech G-15](G-15.md), [:picoLCD](picoLCD.md), [Electronic Assembly](EA232Graphic.md)
- updated drivers: [:TREFON](TREFON.md), [:Crystalfontz](Crystalfontz.md), [:BWCT](BWCT.md), [:LCD-Linux](LCD-Linux.md), [:serdisplib](serdisplib.md), [:M50530](M50530.md), [:T6963](T6963.md)
- new widgets: [Image](widget_image.md), [Timer](widget_timer.md), [Keypad](widget_keypad.md), [GPO](widget_gpo.md)
- new plugins: [file](plugin_file.md), [mpd](plugin_mpd.md), [string::strupper()](plugin_string.md), [KVV](plugin_kvv.md), [iconv](plugin_iconv.md)
- *dynamic properties* for most widgets (evaluated at runtime)
- **bold** font for graphic displays
- [Layers](Layout.md)
- graphic subsystem changed to full-color RGBA
- [:HD44780](HD44780.md) power supply from parport
- lots of minor fixes and enhancements

Any feedback on this release candidate is welcome!

---

## 2007-01-14 LCD4Linux switched from CVS@!SourceForge to SVN@Trac

Finally I decided to migrate the whole repository (with history! thanks to [Tailor](http://darcs.net/DarcsWiki/Tailor) and Sam!) from the SourceForge CVS repository to a Subversion repository managed by Trac. Now the [Source Browser](browser_.md) and [Time Line](.._timeline.md) are filled with life, and I think this looks great!

Please have a look at the [Download page](Download.md) for details on how to use the subversion repository!

Note that the CVS repository on SourceForge will **not** be updated any longer; I'm looking forward to close it somehow...

---

## 2006-08-06 size DOES matter!

![](images/LEDMatrix-splash.jpg)

Till Harbaum (the guy behind [LCD2USB](LCD2USB.md)) developed a **real big** LED display called [LEDMATRIX](http://www.harbaum.org/till/ledmatrix), and added [support](LEDMatrix.md) for it to LCD4Linux. Now, that's what I call a *huge display* :-)

---

## 2006-06-26 CVS hostname on SourceForge changed!

The [SourceForge](http://sourceforge.net) Team did rearrange their CVS servers lately, so the hostname for (anonymous and developer) CVS access did change! The correct CVS hostname for lcd4linux is **lcd4linux.cvs.sourceforge.net**. See the [download page](Download.md) for details.

Edit 2007-01-14: Forget about that. We switched to Subversion, and the repository is managed by Trac. See the [download page](Download.md) for details.

---

## 2006-02-26 Mäusekino

![](images/includ.jpg)

Thanks to Wolfgang Astleitner and his great [serdisplib](http://serdisplib.sourceforge.net) library, LCD4Linux runs on the graphic display made by [INCLUD](http://www.includ.de), which has been described in the german computer magazine [c't](http://www.heise.de/ct).

Some more preview pictures can be found [here](http://serdisplib.sourceforge.net/preview/).

Since 2006-04-12 the hardware page for c't includ usb display are added to the serdislib. [c't includ usb display](http://serdisplib.sourceforge.net/ser/usb_ctinclud.html) at the serdisplib Page.

---

## 2006-01-26 Get rid of your printer port adapter now!

![](images/LCD2USB.jpg)

Till Harbaum developed a cheap (about 5 to 10 Euros without display and pcb) do-it-yourself [USB adapter](http://www.harbaum.org/till/lcd2usb) for HD44780-based displays, and wrote a [LCD4Linux driver](LCD2USB.md). Amazing!

---

## 2006-01-05 LCD4Linux goes graphic!

Thanks to Theo Schneider, we got a [driver](LUI.md) for these really nice displays from [LCDShop24](http://tilofranz.net/lcdshop/) using the **LCD-USB-Interface** by [Wallbraun Electronics](http://wallbraun-electronics.de).

![](images/LUI1micro.jpg)

This driver supports loading of a background image, that's why the result looks *that cool*.

It appears that these displays are currently not available.

" By the electrical and electronics equipment law and thereby, entered into force since March 06
, we saw ourselves to connected disproportionately high costs
unfortunately to adjust forced the production and the selling of the diagram displays for the time being."

This is a real shame.

---

## 2005-12-19 GPO's are back!

Support for GPO's (General Purpose Output's) has been added to lcd4linux again. At the time of writing this, only the [HD44780](HD44780.md) and [LPH7508](LPH7508.md) drivers have support for GPO's, but the framework is done, and other drivers will follow soon!

GPO's are treated as a special form of [widgets](widget_gpo.md) and are mapped in the [layout](Layout.md) section.

---

## 2005-10-26 LCD4Linux arrived in Debian

Thanks to Norbert Tretkowski there's a lcd4linux package in the official debian unstable repository.

http://packages.debian.org/unstable/utils/lcd4linux

---

## 2005-09-14 ANNOUNCE: David

I proudly announce the birth of David, our first child, on 9. September 2005.

![](images/david.jpg)

I'm a little bit disappointed that he hasn't got a display, not even a small one :-)

He's a geek baby, so he already set up his own homepage: http://home.pages.at/david05

I'm afraid he will eat up all my spare time in the next weeks, so there will be not too much time left for lcd4linux :-(

---

## 2005-06-11 LCD4Linux-0.10.0 released

A good day starts with a new release...

changes between 0.9.* and 0.10.0:
- nearly everything!

changes between 0.10.0-RC1 and 0.10.0:

- new driver 'LCDTerm'
- new driver 'LCD-Linux'
- new driver 'SimpleLCD'
- new driver 'Trefon'
- new driver 'serdisplib'
- new plugin 'statfs'
- new plugin 'python'
- new functions 'min()' and 'max()'
- HD44780 supports multiple displays
- HD44780 software-controlled backlight
- M50530 supports displays with different internal layout
- plugins initialize on first-use (no more i2c and mysql warnings on startup)
- Evaluator speedup

---

## 2005-05-13 LCD4Linux supports serdisplib

There's a new driver called *serdisplib* which uses the great [serdisplib](http://serdisplib.sourceforge.net) library from Wolfgang Astleitner to control various displays.

*serdisplib* is (or was) a library to drive serial displays with built-in controllers.\<br>
Starting with version 1.95, this limitation is no longer true because support was extended to parallel driven displays. anyhow: the name 'serdisplib' will not change.

The *serial* in *serial display* characterises the way of how the data is transferred to the display controller: data is sent bit by bit using a single input line. Several (few) other lines are controlling things like timing (clock), data or command, ...

supported displays amongst others are:

- Nokia 3210, 3310, 3315, 3330, 3350, 3410, 5110, 5120, 5130, 5160, 6110, 6150, 6210, 7110
- Ericsson A1018, T20, T28, T29
- SED 133x series
- SED 153x series (ALPS LSU7S1011A, Optrex 323)
- NEC 21a pager (skyper)
- Toshiba T6963

*kudos to Wolfgang for this great piece of software!*

---

## 2005-04-23 LCD4Linux runs on mipsel!

Thanks to Sebastian, lcd4linux compiles and runs on MIPS embedded linux!

![](images/mipsel-med.jpg)

What you see [here](https://ssl.bulix.org/projects/lcd4linux/attachment/wiki/News/mipsel-big.jpg) is a Asus WLAN-Harddisk, where the firmware has been replaced with linux. LCD4Linux controls a [BWCT](BWCT.md) USB display.

This is cool stuff, isn't it?

---

## 2005-01-09 LCD4Linux-0.10.0-RC1 released

After quite a long time, there's a new release of LCD4Linux. This code has been stable for nearly a year now, but lacked documentation. For there's been a fundamental redesign, I didn't release without docs. But now, as we have the wiki, documenting is that easy that I decided to release a candidate (to put some pressure on us developers :-)

The release is avaliable from the Sourceforge Files Page: http://sourceforge.net/project/showfiles.php?group_id=1310

Please test and enjoy!

---

## 2005-01-09 New LCD4Linux Homepage announced
Today I changed the homepage links on SourceForge and Freshmeat, and announced the new Homepage on lcd4linux-users. So the Wiki goes online!

---

## 2004-09-24 Support for BWCT USB LCD finished

The driver is finished, works fine, and is available from CVS. Hey, libusb programming is that easy!

---

## 2004-09-18 Upcoming support for Nexcom blade servers

![](images/nexcom.jpg)

[open systems ag](http://www.open.ch/) from switzerland donated such a [Nexcom](http://www.nexcom.com.tw/) machine equipped with a small 16x2 display, and a little keypad with four keys. Thanks a lot!

The display is already working with a slightly modified HD44780 driver, and I can poll for keypresses. This means LCD4Linux will soon support keypads!

---

## 2004-09-17 New USB to HD44780 Interfaces

The german company [BWCT](http://www.bwct.de/) produces a [cute little interface board](http://www.bwct.de/lcd.html) to connect a standard HD44780 display to the USB bus. I mailed them today, got an answer immediately, and a development sample is on its way to me. So LCD4Linux will support their interfaces very soon!

---

## 2004-06-22 Support for the new CompactTerminals from Beckmann+Egle

I just received a complete [CompactTerminals](http://www.bue.de/produkte-und-dienstleistungen/ct.html) set donated by [Beckmann+Egle](http://www.bue.de/), including a 20x4 Display, a I/O module, a keyboard module, and a LAN module! Thank you guys! \<br>
Especially the LAN module is *really cool* stuff: I can connect a display via ethernet, and watch the status of my server (which is in another room). This is exactly what I've been looking for! \<br>
These displays and the extension modules will soon be supported by the CVS version, which will be released as 0.10 as soon as we finished the documentation.

---

## 2004-05-09 Slides from my LCD4Linux presentation on the *Grazer LinuxTage 04* available

I just uploaded the (german language) slides, they are available for [OpenOffice](http://www.openoffice.org) Impress or as PDF.

---

## 2004-04-08 LCD4Linux will be present on Grazer LinuxTage 04

I will give a talk about LCD4Linux on Saturday, May 08 2004, on the [Grazer LinuxTage 04](http://www.linuxtage.at/). Details about the talk can be found at http://www.linuxtage.at/?id=39

---

## 2003-12-09 Some impressions from LinuxDay.at

[Here](http://lcd4linux.sourceforge.net/LinuxDay2003/main.html) you can find some photos from lcd4linux at the [LinuxDay 03](http://www.linuxday.at/) in Dornbirn/Austria.\<br>
Additional Photos can be found on the [LinuxDay Homepage](http://fotos2003.linuxday.org/), on the [fli4l Gallery](http://www.fli4l.de/gallery/linuxday_2003) and on [Till Kamppeter's](http://www.linuxprinting.org/till/linuxdayvorarlberg2003/photos) page.

---

## 2003-10-27 lcd4linux binary packages for SuSE Linux

Thanks to Thomas Siedentopf from [SuSE](http://www.suse.de/) in Nuremberg, lcd4linux is available as binary packages for different SuSE distributions (currently 8.1, 8.2 and the brand-new 9.0)

---

## 2003-09-27 lcd4linux will be present on LinuxDay 03

Stefan Krister from the [fli4l](http://www.fli4l.org/)/[eisfair](http://www.eisfair.org/) team invited me to the [LinuxDay 03](http://www.linuxday.at/) in Dornbirn/Austria on Nov 15 2003. I will be present at the fli4l/eisfar stand, showing some displays, talking to a lot of people, and having a good time! I'd be glad to meet you there!

---

## 2003-09-19 lcd4linux 0.9.11 released

This release includes some major enhancements:

- Icons! Animations! Heartbeat!
- HD44780 4-bit-mode (thanks to Martin Hejl)
- HD44780 improved timings (thanks to Ole Dreessen)
- double-buffering for all drivers (should improve performance and lower CPU usage a lot!)

---

## 2003-09-11 lcd4linux has icons!

![](images/icons1.gif)
![](images/icons2.gif)

Think of animations, icons, heartbeat, ....\<br>
Note that these animated GIF's are not a fake! lcd4linux can produce exactly the above output on your display! In fact, these images were created with lcd4linux's PNG driver.\<br>
This code will be released real soon now (tm), therefore I'm looking for beta testers for the code in the CVS!

---

## 2003-08-14 lcd4linux 0.9.10 released

This release includes small bugfixes and minor enhancements:

- uClibc compatibility (thanks to Luis F. Correia)
- lcd4linux creates and handles its own PID file
- some compiler warnings have been cleaned up

---

## 2003-07-30 lcd4linux 0.9.9 released

finally...!

Note that the version numbering scheme changed: This is lcd4linux 0.9.9 (instead of 0.99), the next release will be 0.9.10.

Changes in 0.9.9:

- new version number scheme
- moved documentation to web page
- virtual rows, scrolling
- DVB client
- parallel port abstraction
- gcc3 issues
- sensors factor and offset

New drivers in 0.9.9:

- Mitsubishi M50530
- [USBLCD](http://www.usblcd.de)
- Toshiba T6963
- [MatrixOrbital](http://www.matrixorbital.com) LK202
- [Cwlinux](http://www.cwlinux.com) CW12232 CW1602

---

## 2001-09-04 lcd4linux 0.98 released

more than a year after 0.97, there is a new release!

- lots of fixed bugs
- improved signal handling
- uses syslog
- supports GPO's (general purpose outputs, e.g. to connect a LED)
- improved delay loop (no more calibration necessary)
- PNG generation
- curses-based text driver
- plugins: the output of up to 9 external programs can be displayed
- ISDN online/offline status can be displayed with a LED
- APM support
- mail and news client (local mbox, POP, IMAP, NNTP)
- new configure option --with-drivers=<list>
- seti@home client
- simple web-server driver
- supports new (kernel 2.4) ppdev to access parallel port with ioctl()

---

## 2000-08-07 lcd4linux 0.97 released!

After quite a long time, I finally managed to release 0.97, which contains a lot of improvements:

- [CrystalFontz](http://www.crystalfontz.com) driver: thanks to Herbert Rosmanith!
- HD44780-driver: thanks to myself :-)
- support for PPP throughput.
- support for Kernel 2.4: disc I/O is determined correctly, and real troughput (bytes, not only packets!) is reported for network interfaces.

---

## 2000-04-03 lcd4linux 0.96 with KDE integration released!

- lcd4linux can now swallow on the K Panel! See README.KDE for details.
- This release should fix some of the bugs of the X11 driver.
- You can overwrite entries from the config file by using the command line option '-c key=value'
- Gaps can have a size of -1, which means that they use the size of a pixel.

---

## 2000-03-28 lcd4linux 0.95 released!

- This is the first release with a driver for the X Window System.
- The X11-Driver look great, needs only very low cpu time and bandwidth. You will get a smooth display even over a 64kbit ISDN line!
- There's also a raster driver which produces PPM output.
- Many thanks to Herbert Rosmanith for his great work!

---
