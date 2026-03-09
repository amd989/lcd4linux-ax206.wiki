# Raster driver

This driver is intended to create various raster formats, at the moment there is support for binary PPM (portable pixmap) and PNG.

The driver creates the output file(s) specified with the -o switch. The parameter is used as a format string for sprintf(), if you specify '%d' in the output file, files with a sequence number will be created.

The output file is first created with a '.tmp' extension, this temporary file will be written and closed, and finally (atomically) renamed. This way you can be shure that you will always get a complete file, but its contents changes every 'tick' milliseconds.

## Configuration:

The driver needs/supports the following entries in lcd4linux.conf:

**Display**: must be either "PPM" or "PNG" \<br>
**size**: [:columns](columns.md)x[:rows](rows.md), e.g. "20x4" \<br>
**font**: [:xrex](xrex.md)x[:yres](yres.md), at the moment only "5x8" and "6x8" supported. \<br>
**pixel**: [:pixelsize](pixelsize.md)+[:pixelgap](pixelgap.md), e.g. "5+1" \<br>
**gap**: [gap](row.md)x[gap](column.md), e.g. "3x3" \<br>
**border**: border width \<br>
**foreground**: color of an active LCD Pixel, must be #rrggbb \<br>
**halfground**: color of an inactive LCD Pixel, must be #rrggbb \<br>
**background**: backlight color, must be #rrggbb \<br>

This may look weird, but it is weird. It's explained in detail on the [X11](X11.md) driver page.

To display this png file continuosly in a web page, follow these instructions:

- Copy the sample png.html to an appropriate place under your htdocs.
- Copy the sample nph-png perl script into your cgi-bin directory, and adjust png.html to contain this directory.
- Adjust nph-png to contain the path/filename of the outputfile (s -o above).
- Start lcd4linux -o path/filename.png.
- If you are on a slow connection to your webserver you might also adjust the $DELAY in nph-png or in lcd4linux.conf.

Note: depending on your webervers configuration, you must rename nph-png to nph-png.pl or npg-png.cgi.

---
