# Bill of Materials — Franklin v1

All prices approximate at time of build (May 2026).

## Core Components

| Component | Details | Source | Est. Cost |
|---|---|---|---|
| Raspberry Pi Zero 2W | 64-bit, 512MB RAM | Adafruit / PiShop | ~$15 |
| Waveshare 2.9" e-Paper Module V2 | 296×128, B&W, SPI | Waveshare / Amazon | ~$18 |
| MicroSD Card | 16GB+ SanDisk or Samsung | Amazon | ~$8 |
| USB Power Bank | 5V/2A minimum | On hand | — |

## Wiring & Connections

| Component | Details | Source | Est. Cost |
|---|---|---|---|
| Jumper wires (female-female) | For display GPIO connections | Amazon | ~$5 |
| Momentary tactile switch | Normally-open, Adafruit tactile button | Adafruit | ~$2 |
| Micro USB data cable | Must support data, not charge-only | On hand | — |

## v1 Total (purchased components)

| | |
|---|---|
| Estimated total (excluding on-hand items) | ~$48 |

---

## Planned v2 Additions

| Component | Details | Est. Cost |
|---|---|---|
| PiSugar 2 | LiPo charger + 5V boost + RTC, GPIO mount | ~$25–30 |
| LiPo Battery | 2000mAh+ recommended for field use | ~$10–15 |
| Enclosure | TBD | TBD |

## Notes

- The Adafruit Micro-Lipo Charger (USB-C) is **not** suitable for powering the Pi directly — it outputs raw LiPo voltage (~3.7V), not 5V. A boost converter or purpose-built solution like PiSugar 2 is required.
- The Adafruit Push-button Power Switch Breakout is also **not** suitable as a power solution — it is a MOSFET switch only, not a voltage regulator.
- Data-capable USB cable is critical for SSH access. Charge-only cables will power the Pi but will not enumerate the USB gadget ethernet interface.
