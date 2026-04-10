# Download

---

## AX206 Fork — Pre-built Packages

The [lcd4linux-ax206 fork](https://github.com/amd989/lcd4linux-ax206) provides pre-built packages via its own APT, DNF, and FreeBSD pkg repositories. These are built automatically by CI and are the recommended way to install on supported systems.

Packages are built for:

| Platform | Architectures |
| --- | --- |
| Debian / Ubuntu / Raspberry Pi OS | amd64, arm64, armhf |
| Rocky / RHEL / Fedora | x86_64, aarch64 |
| FreeBSD | amd64 |

### Debian / Ubuntu / Raspberry Pi OS

```bash
# Add repository key and source
curl -fsSL https://amd989.github.io/lcd4linux-ax206/gpg.key | sudo gpg --dearmor -o /usr/share/keyrings/lcd4linux-ax206.gpg
echo "deb [signed-by=/usr/share/keyrings/lcd4linux-ax206.gpg] https://amd989.github.io/lcd4linux-ax206 stable main" | sudo tee /etc/apt/sources.list.d/lcd4linux-ax206.list

sudo apt update
sudo apt install lcd4linux-ax206
```

Or use the convenience script:

```bash
curl -fsSL https://amd989.github.io/lcd4linux-ax206/setup.sh | sudo bash
```

### Rocky / RHEL / Fedora

```bash
sudo curl -fsSL https://amd989.github.io/lcd4linux-ax206/setup-rpm.sh | sudo bash
sudo dnf install lcd4linux-ax206
```

### FreeBSD

```bash
curl -fsSL https://amd989.github.io/lcd4linux-ax206/setup-pkg.sh | sudo sh
sudo pkg install lcd4linux-ax206
```

### GitHub Releases

Pre-built `.deb`, `.rpm`, and FreeBSD `.pkg` files are also attached directly to each [GitHub Release](https://github.com/amd989/lcd4linux-ax206/releases) if you prefer to download and install manually.

---

## Building from Source

See the [README](https://github.com/amd989/lcd4linux-ax206#building-from-source) for build dependencies and instructions.

---

---

## Legacy Upstream Packages

> **Note:** The sections below refer to packages for the original upstream LCD4Linux project, not this fork. They are kept here for historical reference but may be outdated or point to stale package versions.

### openSUSE Packages

Since SuSE Linux 9.1, lcd4linux is part of the distribution.

You can find packages for different openSUSE versions at:
http://software.opensuse.org/download/LCD

---

### Gentoo Linux Packages

LCD4Linux is an official package of Gentoo Linux. See http://packages.gentoo.org for details.

---

### Arch Linux Packages

lcd4linux is available in AUR: https://aur.archlinux.org/packages/lcd4linux-git

---

### Debian / Ubuntu (upstream)

The upstream lcd4linux package is in Debian and Ubuntu, but it tracks the old 0.10 release and does not include AX206 support:

- Debian: http://packages.qa.debian.org/l/lcd4linux.html
- Ubuntu: https://launchpad.net/ubuntu/+source/lcd4linux

---

### GitHub Mirror of Upstream Source

A mirror of the old SourceForge repository is available at https://github.com/jmccrohan/lcd4linux.
