![](images/Palm-Logo.png)

LCD4Linux can control a PalmPilot handheld running [PalmOrb](http://palmorb.sourceforge.net), a little progam that emulates a MatrixOrbital LK204-25 Display.

![](images/PalmOrb.png)

Instead of a real Palm, you can even use [POSE](http://sourceforge.net/projects/pose), the Palm OS Emulator (that's where I got the picture from).

Note that there are two ways to drive your Palm:

1. The MatrixOrbital "LK204-25" driver and [PalmOrb](http://palmorb.sourceforge.net)
 2. The experimental "PalmPilot" Driver: not yet supported!

## Configuration:

The driver needs/supports the following entries in lcd4linux.conf:

**Display**: "LK204-25" \<br>
**Port**: serial device the Palm is attached to (e.g."/dev/ttyS2") \<br>
**Speed**: "19200" (fixed) \<br>

---
