import os


# --------------------
class Helper:
    # --------------------
    def __init__(self):
        self._log_path = os.path.join('out', 'ver', 'ver.log')

    # --------------------
    @property
    def log_path(self):
        return self._log_path

    # --------------------
    def cleanup(self):
        if os.path.isfile(self._log_path):
            os.remove(self._log_path)

    # --------------------
    def read_log(self):
        with open(self._log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines

    # --------------------
    def tm_to_float(self, tm_str):
        # assume 00:00.000
        parts = tm_str.split(':')
        minutes = float(parts[0])
        seconds = float(parts[1])
        # print(f'@@@@ "{tm_str}" {minutes * 60 + seconds}')
        return minutes * 60 + seconds


helper = Helper()
