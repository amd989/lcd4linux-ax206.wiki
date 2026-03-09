![](images/skyper.jpg)

This driver controls the display module of an NEC 21a Pager (also known as *skyper* in germany) to a parallel port and drives it using [serdisplib](http://serdisplib.sourceforge.net).

NEC 21a display modules are controlled using an on-board SED1561 controller.

For details about serdisplib itself, connecting and wiring, installation and so on go to the [nec21a](http://serdisplib.sourceforge.net/ser/nec21a.html) section of the [serdisplib project page](http://serdisplib.sourceforge.net).

For details about the serdisplib driver of lcd4linux go to the [serdisplib](serdisplib.md) section of the LCD4Linux wiki.

---

## Example

```
Display Skyper {
    Driver  'serdisplib'
    Model   'NEC21A'
    Port    'PAR:/dev/parports/0'
    Options ''
}
```

---
