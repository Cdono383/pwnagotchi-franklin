# config/

Configuration files for Franklin v1.

## Files

| File | Location on Device | Purpose |
|---|---|---|
| `config.toml` | `/etc/pwnagotchi/config.toml` | Main pwnagotchi configuration |
| `shutdown_button.py` | `/usr/local/bin/shutdown_button.py` | GPIO3 shutdown/wake button script |
| `shutdown_button.service` | `/etc/systemd/system/shutdown_button.service` | systemd service for shutdown button |

## Deployment

On a fresh flash, copy `config.toml` to the `bootfs` partition of the SD card before first boot. It will be consumed and moved to `/etc/pwnagotchi/config.toml` automatically.

For the shutdown button, SSH in after first boot and deploy manually:

```bash
sudo cp shutdown_button.py /usr/local/bin/shutdown_button.py
sudo cp shutdown_button.service /etc/systemd/system/shutdown_button.service
sudo systemctl enable shutdown_button.service
sudo systemctl start shutdown_button.service
```
