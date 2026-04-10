# GraphicBar Widget

The GraphicBar widget is a pixel-based bar graph for graphics displays. It differs from the standard [Bar widget](widget_bar) in several ways:

- Single value only (no split-bar kludge)
- Pixel-level sizing and positioning
- Supports negative minimum values (bar grows from the zero crossing)
- Color thresholds for value ranges (e.g. green → yellow → red)

Added in the [AX206 fork](https://github.com/amd989/lcd4linux-ax206).

```
Widget <name> {
    class       'GraphicBar'
    expression  <expr>
    length      <number>
    width       <number>
    direction   <char>
    min         <number>
    max         <number>
    color       <color>
    background  <color>
    valuelow    <number>
    colorlow    <color>
    valuehigh   <number>
    colorhigh   <color>
    style       <char>
    update      <number>
}
```

---

## Parameters

| **expression** | Value to display (numeric expression) |
| --- | --- |
| **length** | Length of the bar axis in pixels |
| **width** | Thickness of the bar in pixels |
| **direction** | Bar growth direction: `'N'` (north/up), `'E'` (east/right, default), `'S'` (south/down), `'W'` (west/left) |
| **min** | Axis minimum value. If omitted, auto-ranges |
| **max** | Axis maximum value. If omitted, auto-ranges |
| **color** | Bar color as RGB/RGBA hex. Default: bright green `'00ff00'` |
| **background** | Background color as RGB/RGBA hex. Default: dark gray `'333333'` |
| **valuelow** | Threshold below which `colorlow` is used |
| **colorlow** | Bar color when value ≤ `valuelow` |
| **valuehigh** | Threshold above which `colorhigh` is used |
| **colorhigh** | Bar color when value ≥ `valuehigh` |
| **style** | Set to `'H'` for a hollow (outline-only) bar |
| **update** | Update interval in milliseconds. Default: 1000 |

---

## Example

```
Widget RAM_Bar {
    class      'GraphicBar'
    expression  meminfo('MemTotal') - meminfo('MemFree')
    length      100
    width       8
    direction   'E'
    min         0
    max         meminfo('MemTotal')
    color       '3399ff'
    background  '222222'
    valuehigh   80
    colorhigh   'ff4444'
    update      1000
}
```

---

*This widget is available in the [AX206 fork](https://github.com/amd989/lcd4linux-ax206). See [Widgets & Layout](layout) for all widget types.*
