import os
import logging
from datetime import datetime
import pwnagotchi.plugins as plugins
import pwnagotchi.ui.fonts as fonts
from pwnagotchi.ui.components import LabeledValue
from pwnagotchi.ui.view import BLACK


class ProbeLogger(plugins.Plugin):
    __author__ = 'Franklin'
    __version__ = '1.0.0'
    __license__ = 'GPL3'
    __description__ = 'Logs probe requests to CSV and displays count + most recent SSID on display'

    def __init__(self):
        self.probe_count = 0
        self.last_ssid = '-'
        self.seen = set()
        self.log_dir = '/root/probes'
        self.log_file = None

    def on_loaded(self):
        os.makedirs(self.log_dir, exist_ok=True)
        self.log_file = os.path.join(self.log_dir, 'probes.csv')
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w') as f:
                f.write('timestamp,mac,ssid\n')
        logging.info('[probe_logger] loaded — logging to %s', self.log_file)

    def on_ui_setup(self, ui):
        ui.add_element('probes', LabeledValue(
            color=BLACK,
            label='PRB',
            value='0 -',
            position=(0, 90),
            label_font=fonts.Bold,
            text_font=fonts.Medium
        ))

    def on_ui_update(self, ui):
        ssid = self.last_ssid
        if len(ssid) > 14:
            ssid = ssid[:13] + '~'
        ui.set('probes', f'{self.probe_count} [{ssid}]')

    def on_unfiltered_ap_list(self, agent, access_points):
        for ap in access_points:
            for client in ap.get('clients', []):
                mac = client.get('mac', '')
                for ssid in client.get('probes', []):
                    if not ssid:
                        continue
                    key = f'{mac}:{ssid}'
                    if key not in self.seen:
                        self.seen.add(key)
                        self.probe_count += 1
                        self.last_ssid = ssid
                        try:
                            with open(self.log_file, 'a') as f:
                                ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                                f.write(f'{ts},{mac},{ssid}\n')
                        except Exception as e:
                            logging.error('[probe_logger] write error: %s', e)
