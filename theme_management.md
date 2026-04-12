# Theme Management

The `lcd4linux-ax206-themes` package ships 39 pre-built themes and a CLI tool (`lcd4linux-theme`) for switching between them without manually editing config files.

## Installation

```bash
sudo apt install lcd4linux-ax206-themes
```

This installs:
- `/usr/bin/lcd4linux-theme` — the theme management CLI
- `/usr/share/lcd4linux/themes/` — 39 pre-built themes with background images
- `/usr/share/lcd4linux/fonts/` — bundled TrueType font families

## Commands

### List available themes

```bash
lcd4linux-theme list
```

Prints all installed themes with a short description. Example output:

```
Available themes:

  Cyberdeck                    Multi-gauge: CPU, GPU, RAM, fan, FPS, network
  Cyberpunk                    Cyberpunk 2077-styled system monitor
  SimpleBlue                   Blue: CPU, RAM, GPU, temperature
  SimpleBlueGauge              Blue with radial arc gauges
  ...

Use 'sudo lcd4linux-theme apply <name>' to activate a theme.
```

### Apply a theme

```bash
sudo lcd4linux-theme apply SimpleBlue
```

This:
1. Backs up your current `/etc/lcd4linux/lcd4linux.conf` to a timestamped `.bak` file
2. Copies the theme config to `/etc/lcd4linux/lcd4linux.conf`
3. Restarts the `lcd4linux-ax206` service if it is running

### Check the current theme

```bash
lcd4linux-theme current
```

Shows which theme was last applied. If you have manually edited the config since applying, it notes that the config may have been modified.

## How it works

Theme configs use relative paths for background images and fonts:

```
file 'themes/SimpleBlue/background.png'
font 'fonts/generale-mono/GeneraleMonoA.ttf'
```

The systemd service sets `WorkingDirectory=/usr/share/lcd4linux`, so these paths resolve correctly against the installed data directory without any path editing required.

## Available themes

See the [Theme Gallery](https://github.com/amd989/lcd4linux-ax206/tree/master/themes) for previews and descriptions of all 39 themes, organized by style category.

| Category | Themes |
|---|---|
| Landscape | Cyberdeck, LandscapeEarth, LandscapeMagicBlue, LandscapeModernDevice35 |
| Cyberpunk / Terminal | Cyberpunk, Cyberpunk-net, bash-dark-green, bash-dark-green-gpu |
| Simple (color variants) | SimpleBlue, SimpleGreen, SimpleRed, SimpleOrange, SimpleYellow, SimplePurple + Fall/Gauge variants |
| Fire & Neon | SimpleFire, SimpleFireGauge, SimpleNeon, SimpleNeonGauge, SimpleCyberpunkGauge, SimpleMulticolor |
| White | SimpleWhite, SimpleWhite-FreeBSD, SimpleWhiteNas, SimpleWhiteNasIO |
| NAS | NAS |
| Router / Networking | OPNSense |
