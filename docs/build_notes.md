# Build Notes — Franklin v1

Lessons learned, troubleshooting encountered, and decisions made during the v1 build. Kept for reference and portfolio documentation.

---

## Display Selection

**Decision:** Waveshare 2.9" e-Paper Module V2 (296×128) over the more common 2.13" HAT.

**Reasoning:** The extra horizontal real estate on the 2.9" allows for custom UI elements beyond the stock pwnagotchi layout. The standard pwnagotchi UI was designed for the 2.13" (296×122) — the 2.9" is the same width with 6 additional pixels of height, leaving room for additional data rows in a future custom UI.

**Driver string:** `waveshare2in9_v2` — confirmed in jayofelony/pwnagotchi `utils.py`.

**Note:** The 2.9" is a **module**, not a HAT. It does not plug directly onto the GPIO header — it connects via jumper wires using the 8-pin JST connector on the board (BUSY, RST, DC, CS, CLK, DIN, GND, VCC).

---

## Power Solution

**v1:** USB power bank. Simple, reliable, no additional components.

**v2 plan:** PiSugar 2 — purpose-built for Pi Zero, includes LiPo charging, 5V boost converter, RTC, and a built-in soft shutdown button. Sits directly on the GPIO header without soldering.

**Components ruled out:**
- Adafruit Micro-Lipo Charger (USB-C) — charger only, outputs raw 3.7V LiPo. No boost converter. Cannot power the Pi directly.
- Adafruit Push-button Power Switch Breakout — MOSFET on/off switch only, not a voltage regulator. Does not solve the 3.7V → 5V problem.

---

## USB Gadget SSH

**How it works:** The Pi Zero 2W presents itself as a USB ethernet gadget when connected via data cable to a host machine. The pwnagotchi acts as a DHCP server and hands the host an IP in the `10.12.194.x/28` range. SSH to the gateway (`10.12.194.1`).

**Critical requirements:**
- Must use the **data port** on the Pi Zero (closest to center of board, not the end near the SD card)
- Must use a **data-capable USB cable** — charge-only cables will power the Pi but will not enumerate the USB gadget interface
- Cable must be connected **before or during boot** — plugging in after boot will not bring up the interface reliably

**Troubleshooting encountered:**
- Multiple failed SSH attempts traced to charge-only cables — mark known-good data cables
- NetworkManager on Kali can interfere with the usb0 interface — use `sudo nmcli device set usb0 managed no` if needed
- Stale SSH host key after reflashing causes connection refusal — clear with `ssh-keygen -f '/home/user/.ssh/known_hosts' -R '10.12.194.1'`
- Editing `cmdline.txt` to add USB gadget parameters (`modules-load=dwc2,g_ether`) caused SSH to break on subsequent flashes — the jayofelony image has USB gadget support built in. Do not edit `cmdline.txt` or `config.txt`. Only add `config.toml` to the boot partition.

---

## GPIO Shutdown Button

**Implementation:** Momentary normally-open tactile switch between Pin 5 (GPIO3) and any GND pin.

**Why GPIO3:** It is a special pin on the Pi — it functions as both a software shutdown trigger and a hardware wake pin. The same button press that triggers a clean halt will also power the Pi back on from halted state.

**Gotchas:**
- GPIO3 has a built-in hardware pull-up resistor — the RPi.GPIO library will throw a warning about this. It is harmless and expected.
- A **normally-closed** switch will trigger shutdown immediately on wiring. Verify switch type with a multimeter before wiring. The Adafruit tactile switch used in this build is normally-open.
- Wiring GND while the button is in an incorrect position can accidentally ground GPIO3 and trigger shutdown during wiring. Wire slowly and one wire at a time.
- A 30-second startup delay is built into the shutdown script to prevent false triggering during boot.

**systemd service note:** The service file requires `After=network.target` and `Restart=on-failure` with `RestartSec=10` for reliable startup. Earlier attempts with `ExecStartPre=/bin/sleep 15` caused the service to hang in a dead state.

---

## First Boot Results

- Display initialized correctly on first boot with correct `config.toml`
- Franklin identified and began scanning immediately in AUTO mode
- 8 handshakes captured passively in first session (home environment)
- Shutdown button operational — clean halt and wake confirmed

---

## Config Notes

- `config.toml` placed in the bootfs partition is consumed on first boot and moved to `/etc/pwnagotchi/config.toml`. This is normal behavior — not a fault.
- To edit config after first boot: `sudo nano /etc/pwnagotchi/config.toml` over SSH, then reboot.
- `main.personality.deauth` and `main.personality.associate` default to `false` in the jayofelony fork. Set both to `true` for active mode. Always whitelist your own networks before enabling active mode.

---

## v2 Considerations

- PiSugar 2 for clean LiPo integration
- Custom UI plugin to take advantage of extra 2.9" display height
- wpa-sec plugin for automatic handshake upload
- screen_refresh plugin to clear e-ink ghosting
- Finalized enclosure for field deployment
