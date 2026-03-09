## Display Section

```
Display <name> {
    Driver       'SamsungSPF'
    Model        '<string>'
    Font         '<string>'
    Update       '<int>'
}
```

---

## Parameters

| Driver | 'SamsungSPF' |
| --- | --- |
| Port | one in [spf-85h, spf-107h](spf-75h,.md) |
| Font | Normally: '6x8'; With scaletext patch are bigger fonts available. |
| Update | Display update interval im ms |

---

## Examples

```
Display SamsungSPF {
    Driver     'SamsungSPF'
    Model      'spf-75h'
    Font       '12x16'
    Update     500
}
```

---

## Requierments

To build this driver you need libusb and libjpeg.
