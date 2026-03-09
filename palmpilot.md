![](images/Palm-Logo.png)

LCD4Linux can control a PalmPilot handheld running [PalmOrb](http://palmorb.sourceforge.net), a little progam that emulates a [MatrixOrbital](http://www.matrixorbital.com) LK204-25 Display.

![](images/PalmOrb.png)

Instead of a real Palm, you can even use [POSE](http://sourceforge.net/projects/pose), the Palm OS Emulator (that's where I got the picture from).

---

## Display Section

```
Display <name> {
    Driver    'MatrixOrbital'
    Model     'LK204-25'
    Port      <string>
    Speed      19200
    Icons     <number>
}
```

---

## Parameters

| **Driver** | 'MatrixOrbital' |
| --- | --- |
| **Model** | 'LK204-25' |
| **Port** | serial/USB device the Palm is attached to (e.g.'/dev/ttyS2' or '/dev/tts/USB1') |
| **Speed** | 19200 (fixed) |
| **Icons** | Number of user-defined chars reserved for Icons (default: 0) |

---
