import os
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp002Elapsed(unittest.TestCase):
    # --------------------
    @classmethod
    def setUpClass(cls):
        pth.init()

    # -------------------
    def setUp(self):
        print('')
        self.log_path = os.path.join('out', 'ver', 'ver.log')

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pth.term()

    # --------------------
    def test_tp002_elapsed_prefix(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-002', 'elapsed time and prefix in log lines')

        pth.proto.step('verify logger functions')
        self._cleanup()
        log = FalconLogger(self.log_path)
        log.set_format('elapsed')
        i = 0
        log.start(f'{i}:', 'start')
        log.line(f'{i}:', 'line')
        log.highlight(f'{i}:', 'highlight')
        log.ok(f'{i}:', 'ok')
        log.err(f'{i}:', 'err')
        log.warn(f'{i}:', 'warn')
        log.bug(f'{i}:', 'bug')
        log.dbg(f'{i}:', 'dbg')
        log.raw(f'{i}:', 'raw', 'line')

        # enumerated lines
        log.output(None, f'{i}:', 'output (line none)')
        log.output(21, f'{i}:', 'output (line 21)')
        log.output(22, f'{i}:', 'output (line 22)')
        lines = [f'{i}: num_output (line 1)', f'{i}: num_output (line 2)']
        log.num_output(lines)

        # condition checks lines
        log.check(True, f'{i}:', 'check true')
        log.check(False, f'{i}:', 'check false')
        lines = [f'{i}: check_all (line 1)', f'{i}: check_all (line 2)']
        log.check_all(True, 'check_all true title', lines)
        log.check_all(False, 'check_all false title', lines)

        # json
        info = {
            'key1': ['val1']
        }
        log.json(info, f'{i}:', 'json', 'list')

        info = '{ "key2": ["val2"] }'
        log.json(info, f'{i}:', 'json', 'string')

        # excp
        try:
            val = 5
            val = val / 0
        except ZeroDivisionError as excp:
            log.exception(excp)

        # hex
        val = '\x12\x13\x14'
        log.hex(val, f'{i}:', 'hex 3 bytes')
        val = '\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10\x11\x12'
        log.hex(val, f'{i}:', 'hex 18 bytes')
        val = 'abcd'
        log.hex(val, f'{i}:', 'str 4 chars')
        integer_list = [72, 101, 108, 108, 111]  # ASCII values for "Hello"
        val = bytes(integer_list)
        log.hex(val, f'{i}:', 'bytes 5 ints')

        log.full_dts()
        log.save()  # redundant; only for coverage
        log.term()

        lines = self._readlog()
        pth.ver.verify_equal(51, len(lines), reqids=['SRS-007'])
        # no auto DTS line here
        grp = 0
        # e.g.                                           DTS  2025/05/11 13:25:47.965
        pth.ver.verify_regex(lines[grp + 0], r'          DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d',
                             reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ==== 0: start\n', lines[grp + 1], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000      0: line\n', lines[grp + 2], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ---> 0: highlight\n', lines[grp + 3], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 OK   0: ok\n', lines[grp + 4], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ERR  0: err\n', lines[grp + 5], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 WARN 0: warn\n', lines[grp + 6], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 BUG  0: bug\n', lines[grp + 7], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 DBG  0: dbg\n', lines[grp + 8], reqids=['SRS-007'])
        pth.ver.verify_equal('0: raw line\n', lines[grp + 9], reqids=['SRS-007', 'SRS-008'])

        # output related
        grp = 10
        pth.ver.verify_equal('00:00.000  --       0: output (line none)\n', lines[grp + 0], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  --   21] 0: output (line 21)\n', lines[grp + 1], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  --   22] 0: output (line 22)\n', lines[grp + 2], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  --    1] 0: num_output (line 1)\n', lines[grp + 3], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  --    2] 0: num_output (line 2)\n', lines[grp + 4], reqids=['SRS-007'])

        # check related
        grp = 15
        pth.ver.verify_equal('00:00.000 OK   0: check true\n', lines[grp + 0], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ERR  0: check false\n', lines[grp + 1], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 OK   check_all true title: True\n', lines[grp + 2], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 OK      - 0: check_all (line 1)\n', lines[grp + 3], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 OK      - 0: check_all (line 2)\n', lines[grp + 4], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ERR  check_all false title: False\n', lines[grp + 5], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ERR     - 0: check_all (line 1)\n', lines[grp + 6], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ERR     - 0: check_all (line 2)\n', lines[grp + 7], reqids=['SRS-007'])

        # json
        grp = 23
        pth.ver.verify_equal('00:00.000      0: json list\n', lines[grp + 0], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >   {\n', lines[grp + 1], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >     "key1": [\n', lines[grp + 2], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >       "val1"\n', lines[grp + 3], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >     ]\n', lines[grp + 4], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >   }\n', lines[grp + 5], reqids=['SRS-007'])

        pth.ver.verify_equal('00:00.000      0: json string\n', lines[grp + 6], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >   {\n', lines[grp + 7], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >     "key2": [\n', lines[grp + 8], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >       "val2"\n', lines[grp + 9], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >     ]\n', lines[grp + 10], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000  >   }\n', lines[grp + 11], reqids=['SRS-007'])

        # excp
        grp = 35
        pth.ver.verify_delta(0.0, tm_to_float(lines[grp + 0][:9]), 0.002, reqids=['SRS-007'])
        pth.ver.verify_equal(' EXCP division by zero\n', lines[grp + 0][9:], reqids=['SRS-007'])
        pth.ver.verify_equal(' EXCP Traceback (most recent call last):\n', lines[grp + 1][9:], reqids=['SRS-007'])
        pth.ver.verify_regex(lines[grp + 2][9:], r' EXCP   File .*\n', reqids=['SRS-007'])
        pth.ver.verify_equal(' EXCP     val = val / 0\n', lines[grp + 3][9:], reqids=['SRS-007'])
        pth.ver.verify_equal(' EXCP           ~~~~^~~\n', lines[grp + 4][9:], reqids=['SRS-007'])
        pth.ver.verify_equal(' EXCP ZeroDivisionError: division by zero\n', lines[grp + 5][9:], reqids=['SRS-007'])
        pth.ver.verify_delta(0.0, tm_to_float(lines[grp + 5][:9]), 0.002, reqids=['SRS-007'])

        # hex
        grp = 41
        pth.ver.verify_delta(0.0, tm_to_float(lines[grp + 0][:9]), 0.002, reqids=['SRS-007'])
        pth.ver.verify_equal('      0: hex 3 bytes\n', lines[grp + 0][9:], reqids=['SRS-007'])
        pth.ver.verify_equal('          0 0x00: 12 13 14\n', lines[grp + 1][9:], reqids=['SRS-007'])
        pth.ver.verify_equal('      0: hex 18 bytes\n', lines[grp + 2][9:], reqids=['SRS-007'])
        pth.ver.verify_equal('          0 0x00: 01 02 03 04 05 06 07 08   09 0A 0B 0C 0D 0E 0F 10\n',
                             lines[grp + 3][9:], reqids=['SRS-007'])
        pth.ver.verify_equal('         16 0x10: 11 12\n', lines[grp + 4][9:], reqids=['SRS-007'])
        pth.ver.verify_equal('      0: str 4 chars\n', lines[grp + 5][9:], reqids=['SRS-007'])
        pth.ver.verify_equal('          0 0x00: 61 62 63 64\n', lines[grp + 6][9:], reqids=['SRS-007'])
        pth.ver.verify_equal('      0: bytes 5 ints\n', lines[grp + 7][9:], reqids=['SRS-007'])
        pth.ver.verify_equal('          0 0x00: 48 65 6C 6C 6F\n', lines[grp + 8][9:], reqids=['SRS-007'])
        pth.ver.verify_delta(0.0, tm_to_float(lines[grp + 8][:9]), 0.004, reqids=['SRS-007'])

        # full_dts   DTS  2025/05/11 13:25:47.965
        grp = 50
        pth.ver.verify_regex(lines[grp + 0], r'\s+DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d', reqids=['SRS-007'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines


# --------------------
def tm_to_float(tm_str):
    # assume 00:00.000
    parts = tm_str.split(':')
    minutes = float(parts[0])
    seconds = float(parts[1])
    # print(f'@@@@ "{tm_str}" {minutes * 60 + seconds}')
    return minutes * 60 + seconds