# Gauge Widget

The Gauge widget draws a circular arc gauge that fills proportionally to an expression value. It renders a ring segment (or filled pie wedge) using GD, with configurable start angle, sweep, thickness, and fill direction. Supports color thresholds and reverse fill mode.

Added in the [AX206 fork](https://github.com/amd989/lcd4linux-ax206).

```
Widget <name> {
    class       'Gauge'
    expression  <expr>
    width       <number>
    height      <number>
    min         <number>
    max         <number>
    start       <number>
    sweep       <number>
    thickness   <number>
    direction   <char>
    color       <color>
    background  <color>
    valuelow    <number>
    colorlow    <color>
    valuehigh   <number>
    colorhigh   <color>
    reverse     <number>
    update      <number>
}
```

---

## Parameters

| **expression** | Value to display (numeric expression) |
| --- | --- |
| **width** | Width of the bounding box in pixels |
| **height** | Height of the bounding box in pixels |
| **min** | Minimum value of the range. Default: `0` |
| **max** | Maximum value of the range. Default: `100` |
| **start** | Start angle in degrees. GD convention: 0 = 3 o'clock, increases clockwise. Default: `135` |
| **sweep** | Total arc sweep in degrees. Default: `270` |
| **thickness** | Ring thickness in pixels. If `0` or omitted, draws a filled pie wedge instead of a ring |
| **direction** | Fill direction: `'CW'` (clockwise, default) or `'CCW'` (counter-clockwise) |
| **color** | Foreground (filled) arc color as RGB/RGBA hex. Default: bright green `'00ff00'` |
| **background** | Background (unfilled) arc color as RGB/RGBA hex. Use `'000000ff'` for transparent |
| **valuelow** | Threshold below which `colorlow` is used |
| **colorlow** | Arc color when value ≤ `valuelow` |
| **valuehigh** | Threshold above which `colorhigh` is used |
| **colorhigh** | Arc color when value ≥ `valuehigh` |
| **reverse** | Set to `1` to invert fill — foreground shows the *remaining* portion |
| **update** | Update interval in milliseconds. Default: 1000 |

---

## Example

```
Widget CPU_Gauge {
    class      'Gauge'
    expression  proc_stat::cpu('busy', 500)
    width       66
    height      66
    min         0
    max         100
    start       180
    sweep       360
    thickness   5
    color       '35bf5c'
    background  '000000ff'
    valuehigh   80
    colorhigh   'ff4444'
    update      500
    direction   'CCW'
}
```

---

*This widget is available in the [AX206 fork](https://github.com/amd989/lcd4linux-ax206). See [Widgets & Layout](layout) for all widget types.*
