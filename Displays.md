# Displays

![collection-mini.jpg](/collection-mini.jpg)

This a photo of my
[collection](https://ssl.bulix.org/projects/lcd4linux/attachment/wiki/Displays/collection.jpg)
of liquid crystal displays about two years ago. It did grow a lot in the
meantime, but I couldn’t find the time to take a new photo :-) Most of
the displays have been contributed by various folks out there. Thank you
guys!

To check which driver is builtin to the binary type

    lcd4linux -l

Driver for the following devices are available:

- **[Beckmann+Egle](/BeckmannEgle)** MiniTerminals and CompactTerminals
- **[BWCT](/BWCT)** USB-to-HD44780 interface
- **[Crystalfontz](/Crystalfontz)** serial and USB displays
- **[Curses (Text)](/Curses)** for testing and debugging
- **[CwLinux](/CwLinux)** character and graphical displays
- **[4D Systems](/D4D)** Display Graphics Modules
- **[DPF](/DPF)** Digital Photo Frame
- **[Electronic Assembly RS232 Graphic](/EA232Graphic)** serial graphic
  units
- **[EFN and EUG 100](/EFN)** EFN LED modules connected to an ethernet
  to serial converter
- **[Allnet FW8888](/FW8888)** Firewall Appliance
- **[G-15 : Z-10 : Dell M1730](/G-15)** Logitech combined keyboard/LCD
  screen, speaker/LCD and Dell M1730 with Logitech gaming LCD
- **[Hitachi HD44780](/HD44780)** probably the most common LCD
  controller out there!
- **[Image driver](/Image)** to get pictures out of LCD4Linux
- **[IRLCD](/IRLCD)** DIY HD44780 / IR receiver to USB 1.1 interface,
  with ATtiny2313 (based on AVRUSB [AVRUSB
  homepage](http://www.xs4all.nl/~dicks/avr/usbtiny/index.html))
- **[LCD2USB](/LCD2USB)** DIY HD44780 to USB interface [LCD2USB
  homepage](http://www.harbaum.org/till/lcd2usb/)
- **[LCD-Linux](/LCD-Linux)** HD44780 kernel device driver
- **[LCDTerm](/LCDTerm)** serial-to-HD44780 interface
- **[LEDMatrix](LEDMatrix)** DIY ethernet LED matrix display [LEDMATRIX
  homepage](http://www.harbaum.org/till/ledmatrix/)
- **[LPH7508](/LPH7508)** display by [Pollin](http://www.pollin.de)
- **[LUI](/LUI)** LCD-USB-Interface by [Wallbraun
  Electronics](http://wallbraun-electronics.de/)
- **[LW_ABP](/LW_ABP)** Logic Way appliance control panel ABP08, ABP09
  [Logic Way GmbH](http://www.logicway.de/)
- **[Mitsubishi M50530](/M50530)** similar to HD44780, but for larger
  displays
- **[MatrixOrbital](/MatrixOrbital)** serial and USB displays
- **[MatrixOrbitalGX](/MatrixOrbitalGX)** GX Series USB LCD displays
- **[Milford Instruments](/MilfordInstruments)** serial displays
- **[Newhaven driver](/Newhaven)** for various I2C and serial displays
  by Newhaven
- **[Noritake driver](/Noritake)** for various displays by Noritake
- **[Null driver](/NULL)** for testing purposes
- **[Palm Pilot](/PalmPilot)** emulating a MatrixOrbital display
- **[Pertelian](/Pertelian)** serial over usb LCD device
  [Pertelian](http://pertelian.com)
- **[PHAnderson](/PHAnderson)** serial-to-HD44780 controller [PHAnderson
  homepage](http://www.phanderson.com/lcd106/lcd107.html)
- **[picoLCD](/picoLCD)** true USB hid LCD device with keypad, gpo and
  infrared receiver [picoLCD homepage](http://www.mini-box.com/picoLCD)
- **[RouterBoard](/RouterBoard)** driver to connect a HD44780 on their
  LCD header
- **[SamsungSPF](/SamsungSPF)** Samsung digital picture frames, models
  spf-75h, spf-85h, spf-107h
- **[SimpleLCD](/SimpleLCD)** Simple serial terminal display, supports
  an optional and limited vt-100 mode
- **[Skyper](/skyper)** display module of an NEC 21a pager
- **[st2205](st2205)** st2205 based displays, check [the picframe
  project](http://picframe.spritesserver.nl/wiki/index.php/Main_Page)
- **!SureElectronics** LCD Display Board with USB (as part of
  [MatrixOrbital](/MatrixOrbital) driver)
- **[Toshiba T6963](/T6963)** Controller for **large** graphical LCD’s
- **[TREFON USB LCD](/TREFON)** text and graphic displays
- **[ULA 200](ULA_200)** USB-to-HD44780 interface from
  [ELV](http://www.elv.de/)
- **[USBHUB](/USBHUB)** Driver for the port status indicator LEDs on an
  USB HUB
- **[USBLCD](/USBLCD)** USB-to-HD44780 interface
- **[VNC driver](/VNC)** VNC Server
- **[WincorNixdorf BA63 & BA66](/WincorNixdorf)** serial cashier
  displays
- **[X11 driver](/X11)** simulating displays of any size

<!-- -->

- **[serdisplib](serdisplib)** driver for all displays supported by the
  [serdisplib](http://serdisplib.sourceforge.net) project:
  - Optrex 323 displays
  - ALPS display with display module kit by pollin
  - EPSON E0855-2 display with display module kit by pollin
  - generic driver for PCD8544-based displays
  - generic driver for PCF8511-based displays
  - LPH7366 display with backlight
  - LPH7690 display
  - Nokia 7110 display (SED1565-based)
  - NEC 21a (Skyper) display module
  - LPH7508 display module with display module kit by pollin
  - Hyundai HP12542R display module with display module kit by pollin
  - Ericsson T20/T28/T29 i2c-displays
  - Ericsson R520/T65 i2c-displays
  - generic driver for T6963-based displays
  - Toshiba TLX1391 display (T6963-based)
  - T6963-based display module with built-in parallel to serial
    converter
  - generic driver for SED1330/SED1335-based displays
  - generic driver for S1D13700-based displays
  - displays driven by USB13700 USB module
  - driver for Nokia 3510i/3530 displays (S1D15G14-based)
  - driver for Nokia 6100 and compliant displays (S1D15G10-based)
  - generic driver for KS0108-based displays
  - c’t includ USB-display
  - generic driver for LH155-based displays
  - Sharp M078CKA 240x64 (LH155-based)
  - Pictiva 96X36 OLED 1bit
  - Pictiva 96X64 colour OLED 16bit
  - Pictiva 128X64 yellow OLED 4bit
  - linux4media USB-interface E-5i-USB
  - linux4media USB-interface w/ 132x65 colour display
  - displays driven by GOLDELOX-MD1 module
  - Pictiva 256X64 yellow OLED 4bit
  - Alphacool USB-displays 200x64 or 240x128

On the [driver overview](/driverOverview) page the drivers and their
hardware connections are listed.

Due to the modular driver concept of LCD4Linux, it should be very easy
to support other displays. If you have an unsupported display, know a
bit of programming in C, have some spare time and want to read your name
here, read the following [Howto](/driver_howto) and start coding! If you
need help, just [drop us an
email](/mailto/lcd4linux-devel@lists.sourceforge.net).

- **[How to write a new display driver](/driver_howto)**

------------------------------------------------------------------------
