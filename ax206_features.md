# AX206 Fork — Additional Features

This page documents features added across the AX206 fork lineage: [ukoda's fork](https://github.com/ukoda/lcd4linux-ax206) (brightness, driver mirroring, GraphicBar, TrueType background, precision()) and [amd989's fork](https://github.com/amd989/lcd4linux-ax206) (Gauge, Sparkline, FreeBSD port, pre-built packages, themes, Theme Editor), built on top of upstream LCD4Linux.

---

## Display Settings

### Brightness

The `backlight` setting is not linear — it will blank the display or cause flicker at low values. To compensate, a `brightness` setting has been added with a range of 0–100 (default 100). It scales pixel values as a percentage.

**Recommended approach:** set `backlight` to the lowest value that gives a stable backlight, then use `brightness` to dim to your preference. Setting `backlight` higher than needed causes light bleed on black areas.

```
Display dpf {
    driver     'DPF'
    port       'usb0'
    backlight  4
    brightness 70
    ...
}
```

### Display Plugins

A `LCD::brightness` plugin has been added alongside the existing (undocumented) `LCD::backlight` plugin. Both can be called from a Timer widget to adjust the display at runtime — useful for dimming at night.

```
Widget NightDim {
    class      'Timer'
    expression  LCD::brightness(time('H') >= 22 || time('H') < 7 ? 20 : 100)
    update      60000
}
```

---

## Driver Mirroring

Mirroring allows a second driver to show an identical copy of the primary display. The intended use case is a machine with a local physical AX206 display that you also want to view remotely over VNC or X11.

**Requirements:**
- Both drivers must be graphics drivers with the same resolution
- The mirror driver must differ from the main driver

```
Layout  'MyLayout'
Display 'DPF'
Mirror  'VNC'

Display dpf {
    driver      'DPF'
    port        'usb0'
    font        '6x8'
    orientation 0
    backlight   4
    foreground  _white
    background  _black
    basecolor   _black
}

Display VNC {
    Driver       'VNC'
    Font         '6x8'
    Port         '5900'
    Xres         '480'
    Yres         '320'
    Bpp          '4'
    Maxclients   '2'
    Osd_showtime '2000'
}
```

> Tested with DPF paired with VNC or X11 drivers.

---

## `precision()` Function

Formats a floating-point number with a fixed number of decimal places, adding trailing zeros for column alignment. The result is a string, so apply it after any arithmetic.

```
expression  precision(file::readline(F_PW, 3), 3) . ' kW '
```

---

## New Widgets

The AX206 fork adds four new widget types for graphics displays:

| Widget | Description |
| --- | --- |
| [TrueType](widget_truetype) | Text rendered with TrueType fonts |
| [Gauge](widget_gauge) | Circular arc / ring gauge |
| [GraphicBar](widget_graphicbar) | Pixel-based bar graph with color thresholds |
| [Sparkline](widget_sparkline) | Line graph history / trend chart |

---

## Theme Management

The `lcd4linux-ax206-themes` package ships 39 pre-built themes and a CLI tool for switching between them without manually editing config files.

```bash
sudo apt install lcd4linux-ax206-themes

lcd4linux-theme list                    # list all available themes
sudo lcd4linux-theme apply SimpleBlue   # apply a theme (backs up current config)
lcd4linux-theme current                 # show the active theme
```

Themes are installed to `/usr/share/lcd4linux/themes/` and fonts to `/usr/share/lcd4linux/fonts/`. The systemd service sets `WorkingDirectory=/usr/share/lcd4linux` so relative paths in theme configs resolve without any manual path editing.

See **[Theme Management](theme_management)** for full documentation.

---

## Theme Editor

A visual theme editor is included in the `ThemeEditor/` directory of the repository. It is a cross-platform desktop application (Avalonia UI, .NET 10) that lets you open, preview, and edit lcd4linux theme config files without editing raw text.

**Features:**
- Opens any lcd4linux `.conf` file and renders widgets on a scaled canvas
- Drag widgets to reposition them; positions are written back to the `Layout` section on save
- Property panel for editing widget fields — text, colors (with color picker), numbers, dropdowns
- Image widgets display their actual image file on the canvas
- Zoom slider (50%–300%) for detailed layout work
- Undo/redo support
- Detects display orientation from the config and sizes the canvas accordingly

**Building:**

Requires the [.NET 10 SDK](https://dotnet.microsoft.com/download).

```bash
cd ThemeEditor
dotnet build
dotnet run
```

---

*See also: [Themes](https://github.com/amd989/lcd4linux-ax206/tree/master/themes) — 35+ pre-built themes for system monitors and NAS dashboards.*
