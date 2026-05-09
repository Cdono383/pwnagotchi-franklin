# Franklin — Pwnagotchi v1

A field-deployable Wi-Fi handshake capture unit built on the [jayofelony/pwnagotchi](https://github.com/jayofelony/pwnagotchi) fork. Named Franklin. Built as part of a hands-on cybersecurity portfolio focused on RF/wireless security.

---

## Hardware

| Component | Details |
|---|---|
| Brain | Raspberry Pi Zero 2W |
| Display | Waveshare 2.9" e-Paper Module V2 (296×128) |
| Power (v1) | USB power bank |
| Power (planned v2) | LiPo + PiSugar 2 |
| Shutdown button | Momentary tactile switch, GPIO3 → GND |
| Enclosure | TBD |

---

## Display Wiring (SPI — Jumper Wires)

The Waveshare 2.9" V2 is a module (not a HAT) and connects via jumper wires to the GPIO header.

| Display Pin | Pi Zero 2W Pin | GPIO |
|---|---|---|
| VCC | Pin 1 | 3.3V |
| GND | Pin 6 | GND |
| DIN | Pin 19 | GPIO 10 (MOSI) |
| CLK | Pin 23 | GPIO 11 (SCLK) |
| CS | Pin 24 | GPIO 8 (CE0) |
| DC | Pin 22 | GPIO 25 |
| RST | Pin 11 | GPIO 17 |
| BUSY | Pin 18 | GPIO 24 |

> **Note:** VCC must be 3.3V (Pin 1). Do not use 5V — it will damage the display.

---

## Shutdown Button Wiring

A momentary normally-open tactile switch wired between **Pin 5 (GPIO3)** and any available **GND pin** (Pin 9, 14, 20, 25, etc.).

GPIO3 is special on the Pi — it functions as both a shutdown trigger and a wake pin. One button press halts the system cleanly. A second press powers it back on.

---

## Software

- **Image:** [jayofelony/pwnagotchi](https://github.com/jayofelony/pwnagotchi) (latest release, 64-bit)
- **Display driver:** `waveshare2in9_v2`
- **SSH access:** USB gadget ethernet over data port (Pi Zero data port → host machine)

---

## config.toml

```toml
main.name = "Franklin"
main.lang = "en"
main.whitelist = [
  "HomeSSID_2G",
  "HomeSSID_5G"
]

main.plugins.grid.enabled = true
main.plugins.grid.report = false

ui.display.enabled = true
ui.display.type = "waveshare2in9_v2"
ui.display.color = "black"
ui.display.rotation = 0
ui.fps = 0

main.personality.deauth = false
main.personality.associate = false
```

> Set `deauth` and `associate` to `true` for active mode testing on networks you own. Remove network SSIDs from whitelist to allow targeting.

---

## GPIO Shutdown Button Service

Script location: `/usr/local/bin/shutdown_button.py`

```python
import RPi.GPIO as GPIO
import subprocess
import time

time.sleep(30)  # Wait for full boot before listening

GPIO.setmode(GPIO.BCM)
GPIO.setup(3, GPIO.IN, pull_up_down=GPIO.PUD_UP)

while True:
    if GPIO.input(3) == GPIO.LOW:
        time.sleep(0.5)
        if GPIO.input(3) == GPIO.LOW:
            subprocess.run(["sudo", "shutdown", "-h", "now"])
    time.sleep(0.1)
```

Service file: `/etc/systemd/system/shutdown_button.service`

```ini
[Unit]
Description=GPIO Shutdown Button
After=network.target

[Service]
Type=simple
ExecStart=/usr/bin/python3 /usr/local/bin/shutdown_button.py
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable with:
```bash
sudo systemctl enable shutdown_button.service
sudo systemctl start shutdown_button.service
```

---

## SSH Access

Connect via USB data cable (Pi Zero data port, not power port) to host machine.

On host (Kali Linux):
```bash
# Remove stale host key if reflashed
ssh-keygen -f '/home/casey/.ssh/known_hosts' -R '10.12.194.1'

# SSH in
ssh pi@10.12.194.1
```

Default password: `raspberry`

> The pwnagotchi acts as a DHCP server over USB ethernet. The gateway IP is typically `10.12.194.1`. If connection fails, check `ip addr show usb0` for the assigned address and derive the gateway from the subnet.

---

## Operational Notes

- Boot to SSH-ready: approximately 2-3 minutes
- Display holds last image when powered off (e-ink behavior — not a fault)
- Passive mode only by default — no deauth frames transmitted
- PWND counter tracks handshakes captured this session (lifetime total in parentheses)
- Whitelist your own networks to prevent self-targeting in active mode

---

## Roadmap

### v1 (Current)
- [x] Pi Zero 2W + Waveshare 2.9" e-Paper V2
- [x] USB power bank
- [x] GPIO shutdown/wake button
- [x] Passive handshake capture confirmed
- [x] SSH over USB gadget ethernet

### v2 (Planned)
- [ ] PiSugar 2 LiPo battery integration
- [ ] Enclosure (finalized)
- [ ] Plugin additions (wpa-sec upload, screen_refresh, etc.)
- [ ] Custom display UI elements (extended 2.9" real estate)
- [ ] Active mode field testing on owned networks

---

## Legal

This device is built for authorized security testing and educational purposes. Capturing handshakes from networks you do not own or have explicit permission to test is illegal. The whitelist feature exists for a reason — use it.


