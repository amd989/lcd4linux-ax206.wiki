# Beckmann+Egle

![](images/beckmann-und-egle-100.png)

This driver supports the serial "Mini-Terminals" made by [Beckmann+Egle](http://www.bue.de):

```
#!html
<img src="https://ssl.bulix.org/projects/lcd4linux/attachment/wiki/BeckmannEgle/mt20x4-kit.jpg?format=raw" width="200" height="173" />
```

With the upcoming 0.10 version of lcd4linux, the new [CompactTerminals](http://www.bue.de/produkte-und-dienstleistungen/ct.html) will be supported, too.

```
#!html
<img src="https://ssl.bulix.org/projects/lcd4linux/attachment/wiki/BeckmannEgle/ct20x4-kit.jpg?format=raw" width="600" height="455" />
```

These controllers provide a lot of additional features, and my be extended with various modules:

 key module:
```
#!html
<img src="https://ssl.bulix.org/projects/lcd4linux/attachment/wiki/BeckmannEgle/xm-key2x4.jpg?format=raw" width="300" height="222" />
```

 I/O module:
```
#!html
<img src="https://ssl.bulix.org/projects/lcd4linux/attachment/wiki/BeckmannEgle/xm-io.jpg?format=raw" width="300" height="213" />
```

 LAN module:
```
#!html
<img src="https://ssl.bulix.org/projects/lcd4linux/attachment/wiki/BeckmannEgle/xm-net-a.jpg?format=raw" width="300" height="136" />
```

With the current lcd4linux 0.9.11, only the following "!MultiTerminal" display types are supported and must be specified in the configuration with the *Type* key:

| Type | Columns | Rows |
| --- | --- | --- |
| 0 | 16 | 1 |
| 1 | 16 | 2 |
| 2 | 16 | 4 |
| 3 | 20 | 1 |
| 4 | 20 | 2 |
| 5 | 20 | 4 |
| 6 | 24 | 1 |
| 7 | 24 | 2 |
| 8 | 32 | 1 |
| 9 | 32 | 2 |
| 10 | 40 | 1 |
| 11 | 40 | 2 |
| 12 | 40 | 4 |

## Configuration:

The driver needs/supports the following entries in lcd4linux.conf:

**Display**: "BLC100x")\<br>
**Port**: serial device the device is attached to (e.g."/dev/ttyS2")\<br>
**Type**: [:columns](columns.md)x[:rows](rows.md), e.g."40x4")\<br>

---
