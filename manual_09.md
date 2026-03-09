# USAGE

```
lcd4linux -h
```

- print version number and a small help text, then exit

```
lcd4linux -l
```

- list available drivers

```
lcd4linux [[:-c|key=val]] [[:-F]] [[:-f|config-file]] [[:-o|output]] [[:-q]] [[:-v]]
```

- run lcd4linux
- overwrite entries from the config-file with '-c'
- do not fork and detach with '-F'
- use configuration from 'config-file' instead of /etc/lcd4linux.conf
- write picture to 'output' (raster driver only)
- suppress startup splash screen with '-q'
- generate info messages with '-v'
- generate debugging messages with '-vv'
- debug socket traffic too, with '-vvv'

---

# DIAGNOSTICS

lcd4linux on foreground writes (depending on level) to stdout or stderr. The Text-Driver has ist's own diagnostics window.
Started in the background (the default), lcd4linux uses your syslog daemon for logging. Facility is USER, levels are ERR, INFO and DEBUG.

---

# SUPPORTED DISPLAYS

See the [Displays page](Displays.md) for information on supported displays and their configuration.

---

# CONFIGURATION

The configuration file (default: /etc/lcd4linux.conf) has a very simple format: Every line consists of a key and a value, seperated by whitespace (blanks or tabs). Values can contain whitespace, and can be enclosed in single or double quotes. A key must not contain whitespace. Keys are NOT case-sensitive. Order doesn't matter. Empty lines and all text on a line after a '#' will be ignored. If you want to use '#' in a value (think of X11-colors), you have to quote it with a backslash.

Because of security reasons (the configuration may contain usernames/passwords for mail accounts) the config file is assured to be:

- file is a normal file (or /dev/null)
- file owner is owner of program
- file is not accessible by group
- file is not accessible by other

So if you run lcd4linux as root, /etc/lcd4linux.conf has to be:
```
chmod 600
chown root.root
```

The configuration file contains information for different modules of lcd4linux:

## General options:
 **Quiet**: Omit startup splash screen (same as commandline option '-q') Default: 0

## Timing options:

 until 0.9.10, timing was controlled with the following entries:\<br>
 **tick**: time in milliseconds between bar updates\<br>
 **tack**: time in milliseconds between text updates (text can be updated less often than bars, so you get a smooth bar display and readable text)\<br>
 **tau**: time constant (in milliseconds) for damping function (not used by now)\<br>

 starting with 0.9.11, these settings are obsolete, and replaced by the following entries:\<br>
 **Tick.Text**: time in milliseconds between text updates (text can be updated less often than bars, so you get a smooth bar display and readable text). Default: 500 msec\<br>
 **Tick.bar**: time in milliseconds between bar updates. Default: 100 msec\<br>
 **Tick.icon**: time in milliseconds between icon updates (especially animated icons can be updated more oftan than text or bars to get a smooth display. Note that an icon updated does not require a data collection, and therefore does not consume too much CPU time). Default: 100 msec\<br>
 **Tick.gpo**: time in milliseconds between gpo updates. Default: 100 msec\<br>

## Data-specific options:

 **overload**: load average threshold and bar scaling. The %L token (see below) displays a '!' instead of a blank if the current load average exceeds  this value. Load bars are scaled by this value (load=overload gives 100%)\<br>
 **battwarning**: [be documented](to.md) (Default: 10)\<br>
 **SetiDir**: directory where seti@home stores its data files\<br>
 **Wifi.interface**: interface used for data collection (default: "wlan0") \<br>

## Temperature sensors:

 **sensor1**: path to the 1st temperature file (e.g. /proc/sys/dev/sensors/w83781d-isa-0290/temp1) it is important that you use the isa sensors, because the i2c sensors are very slow! \<br>
 **sensor1_min**: temperature where the corresponding bar starts \<br>
 **sensor1_max**: temperature where bar ends \<br>
 **sensor1_factor**, **sensor1_offset**: formula to calculate real temperature: *display_value=raw_value*factor+offset* (lookup the values in your sensors.conf!) \<br>
 **sensor[:2..9](2..9.md)_min**, **_max**, **_factor, _offset**: entries for the 2nd to 9th temperature sensor \<br>

##### Plugins:

 **x1**: command to execute PATH=/usr/local/bin:/usr/bin:/bin  $X1...$X8 is result of command 1..8 in environment\<br>
 **Tick_x1**: delay in ticks (overrides delay_x)\<br>
 **Delay_x1**: delay in seconds (default 1) \<br>
 **Max_x1**: max value for bars (default 100) \<br>
 **Min_x1**: min value for bars (default 0) \<br>
 **x2..9**, **Tick_x2..9**, **Delays_x2..9**, **Max_x2..9**, **Min_x2..9**: entries for plugin 2..9 \<br>

## Mail/News:

 **Mailbox1**: The option string may be a plain mbox file or a pop3/imap4/nntp server string with the following format: \<br>
  *pop3:[:user[:pass](user[_pass.md)@]machine[::port](port.md)* \<br>
  *imap4:[:user[:pass](user[_pass.md)@]machine[::port](port.md)[::dir](dir.md)* \<br>
  *nntp:[:user[:pass](user[_pass.md)@]machine[::port](port.md)[::dir](dir.md)* \<br>
  Port defaults to 110 and 143 respectively. \<br>
  If /dir is not given, INBOX is assumed. \<br>
  If dir is given for nntp: it should be a valid group name with '.' separating items \<br>
  If dir is not given for nntp: all/unread news of subscribed groups from Newsrc are calcualted. \<br>
 **Delay_e1**: delay in seconds for querying the Mailbox !#1 (default 5) \<br>
 **Mailbox2..9**, **Delay_e2..9**: entries for Mailboxes 2..9 \<br>
 **Newsrc**: path/name of your .newsrc file containing subscribed news \<br>
  Note: authorization on newsservers is untested. \<br>
  Note: user and pass may not contain a '/' with above syntax, I hope that's ok. \<br>

## Driver-specific options:

 **Display**: the name of a display driver\<br>
 every driver has its own configuration options (e.g. 'Port', 'Speed', ...)\<br>
 See the [Displays page](Displays.md) for information on supported displays and their configuration.

## Display options:

 **row1**: Text to display in row 1 \<br>
 **row[:2..max](2..max.md)**: Text to display in other rows \<br>

 The text to be displayed can contain specific directives, which will be replaced by the appropriate values, or will create bars or icons:

 **\nnn** will write the ASCII-character nnn (octal) \<br>
 **%token** will be replaced by the value of token \<br>
 **%%** will write a '%' \<br>
 **%$** will write a '$' \<br>
 **%&** will write a '&' \<br>

 **$<direction><length><token>[:+<token>](+<token>.md)** will create a bar with the specified direction and length (in characters) with the value of token. \<br>
 If the driver supports dual bars, you can specify the second value with '+token'. \<br>
 direction can be 'l' (left), 'r' (right), 'u' (up) or 'd'(down). \<br>
 If you specify the direction in upper case, a logarithmic bar will be created. \<br>
 Note that the space occupied by a bar always grows from left to right or from top to bottom, regardless of the direction! \<br>

 **$t<height><token>,<width>** will create a time series bar. The data are displayed like '$u', but are shifted every second 1 pixel to the left.  Currently only displays based on the pixel-driver support this bar type.

 **&<num>** will draw the icon num at this position. For the definition of an icons see below...

## Icons:

 From 0.9.11 lcd4linux can display icons, and even animate them. If you want a 'heartbeat', that's what you're looking for!\<br>
 The icon definition consists of two parts: The number of icons you want to control, and a bitmap for each icon:\<br>
 **Icons**: number of icons

 Keep in mind that every icon you're reserving here is no longer available for bars! As most displays have only eight user-defineable characters, and a dual-bar needs at least five of them, you should not use more than 3 icons in parallel with bars...

 **Icon<num>.Bitmap<row>**: bitmap row row for icon num

 this looks far too complicated. Lets explain it with some examples:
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

 We define the bitmap of a simple (not animated) icon here. Usually an icon has the same size than a character, 5 columns and 8 rows here. The bitmap is defined with two characters, a '.' (dot) for 'pixel not set' and a '*' (asterisk) for 'pixel set'.

 Now for an animated icon:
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

 It's that simple! Just append the second bitmap with a '|' (pipe) character, and you're done! lcd4linux will automatically loop through all bitmaps.

 Your animation can consist of as many bitmaps as you like:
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

## Virtual Rows:

 **Rows**: number of rows to use (may be greater than your display's rows) \<br>
 **Scroll**: number of rows to scroll \<br>
 **Turn**: number of milliseconds between scrolling events \<br>

## General Purpose Outputs:

 **GPOs**: number of outputs to use \<br>
 **GPO1**: Token to use for GPO !#1. The token should return a numeric value, if this value is greater then zero, the output will be enabled, otherwise disabled \<br>
 **GPO[:2..max](2..max.md)**: Token to be used for other GPO's \<br>

## Tokens:

 **o** operating system name ('Linux') \<br>
 **v** operating system release ('2.0.38') \<br>
 **p** processor ('i686') \<br>
 **r** total amount of memory installed (MB) \<br>
 **mt** total memory from /proc/meminfo (kB) \<br>
 **mu** used memory (kB) \<br>
 **mf** free memory (kB) \<br>
 **ms** shared memory (kB) \<br>
 **mb** buffers (kB) \<br>
 **mc** page cache (kB) \<br>
 **ma** application memory (kB) = used - buffer - cache \<br>
 **l1** load average for the past 1 minute \<br>
 **l2** load average for the past 5 minutes \<br>
 **l3** load average for the past 15 minutes \<br>
 **L** '!' if load > overload (from config) \<br>
 **cu** percentage of CPU in user mode \<br>
 **cn** percentage of CPU in niced tasks \<br>
 **cs** percentage of CPU in system mode \<br>
 **cb** percentage of CPU busy (=100-idle) \<br>
 **ci** percentage of CPU idle \<br>
 **dr** disk blocks read \<br>
 **dw** disk blocks written \<br>
 **dt** disk blocks total (read+write) \<br>
 **dm** disk blocks max (read, write) \<br>
 **nr** network bytes received \<br>
 **nw** network bytes transmitted \<br>
 **nt** network bytes total (receive+transmit) \<br>
 **nm** network bytes max (receive, transmit) \<br>
 **ii** ISDN bytes received \<br>
 **io** ISDN bytes sent \<br>
 **it** ISDN bytes total (received+send) \<br>
 **im** ISDN bytes max (received, send) \<br>
 **ic** ISDN connected (0=offline, 1=online) \<br>
 **ti** PPP bytes received \<br>
 **to** PPP bytes sent \<br>
 **tt** PPP bytes total (received+send) \<br>
 **tm** PPP bytes max (received, send) \<br>
 **s1** temperature of sensor 1 \<br>
 **s2** temperature of sensor 2 (up to s9) \<br>
 **bp** battery percentage (APM by now) \<br>
 **bs** battery status ('=' = online, '+' = charging, '-' discharging) \<br>
 **bd** battery duration in s{econds}, m{ins}, h{ours} or d{ays} \<br>
 **hc** seti@home % completed \<br>
 **ht** seti@home time spent on workunit \<br>
 **wl** WIFI link \<br>
 **ws** WIFI signal level \<br>
 **wn** WIFI noise \<br>
 **e*** mails in mailbox 1-9, total mail \<br>
 **u*** mails in mailbox 1-9, unseen mail \<br>
 **x*** output of command 1-9 \<br>

 Please have a look at [lcd4linux.conf.sample](Sample_09.md), where you can find examples of all options and their usage.

---
