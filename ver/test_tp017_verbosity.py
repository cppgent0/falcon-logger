import os
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp017Verbosity(unittest.TestCase):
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
    def test_tp017_0verbosity(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-017', 'verbosity')

        pth.proto.step('verify all functions with verbosity still work')
        self._cleanup()
        log = FalconLogger(self.log_path)
        log.set_format('elapsed')
        log.set_verbose(False)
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

        # excp
        try:
            val = 5
            val = val / 0
        except ZeroDivisionError as excp:
            log.exception(excp)
            log.exception(excp, max_lines=1)

        # hex
        val = '\x12\x13\x14'
        log.hex(val, f'{i}:', 'hex 3 bytes')
        val = '\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10\x11\x12'
        log.hex(val, f'{i}:', 'hex 18 bytes')
        val = 'abcd'
        log.hex(val, f'{i}:', 'str 4 chars')

        log.full_dts()
        log.term()

        lines = self._readlog()
        pth.ver.verify_equal(14, len(lines), reqids=['SRS-008'])
        # no auto DTS line here
        grp = 0
        pth.ver.verify_regex(lines[grp + 0], r'\s+DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d', reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ERR  0: err\n', lines[grp + 1], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 BUG  0: bug\n', lines[grp + 2], reqids=['SRS-009'])

        # output related - none expected

        # check related
        grp = 3
        pth.ver.verify_equal('00:00.000 ERR  0: check false\n', lines[grp + 0], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 ERR  check_all false title: False\n', lines[grp + 1], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 ERR     - 0: check_all (line 1)\n', lines[grp + 2], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 ERR     - 0: check_all (line 2)\n', lines[grp + 3], reqids=['SRS-009'])

        # json - none expected

        # excp
        grp = 7
        pth.ver.verify_equal('00:00.000 EXCP division by zero\n', lines[grp + 0], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 EXCP Traceback (most recent call last):\n', lines[grp + 1], reqids=['SRS-009'])
        pth.ver.verify_regex(lines[grp + 2], r'00:00.000 EXCP   File .*\n', reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 EXCP     val = val / 0\n', lines[grp + 3], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 EXCP           ~~~~^~~\n', lines[grp + 4], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 EXCP ZeroDivisionError: division by zero\n', lines[grp + 5], reqids=['SRS-009'])

        pth.ver.verify_equal('00:00.000 EXCP division by zero\n', lines[grp + 6], reqids=['SRS-009'])

        # hex - none expected

        # full_dts  none expected

    # --------------------
    def test_tp017_1verbosity_ut(self):  # pylint: disable=too-many-statements
        pth.proto.step('verify all functions with verbosity still work in ut mode')
        self._cleanup()
        log = FalconLogger(self.log_path, mode='ut')
        log.ut_clear()
        log.set_format('elapsed')
        log.set_verbose(False)

        log.start('start')
        log.line('line')
        log.highlight('highlight')
        log.ok('ok')
        log.err('err')
        log.warn('warn')
        log.bug('bug')
        log.dbg('dbg')
        log.raw('raw', 'line')

        # enumerated lines
        log.output(None, 'output (line none)')
        log.output(21, 'output (line 21)')
        log.output(22, 'output (line 22)')
        lines = ['num_output (line 1)', 'num_output (line 2)']
        log.num_output(lines)

        # condition checks lines
        log.check(True, 'check true')
        log.check(False, 'check false')
        lines = ['check_all (line 1)', 'check_all (line 2)']
        log.check_all(True, 'check_all true title', lines)
        log.check_all(False, 'check_all false title', lines)

        # json
        info = {
            'key1': ['val1']
        }
        log.json(info, 'json', 'list')

        # excp
        try:
            val = 5
            val = val / 0
        except ZeroDivisionError as excp:
            log.exception(excp)

        # hex
        val = '\x12\x13\x14'
        log.hex(val, 'hex 3 bytes')
        val = '\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10\x11\x12'
        log.hex(val, 'hex 18 bytes')
        val = 'abcd'
        log.hex(val, 'str 4 chars')

        log.full_dts()
        log.term()

        pth.ver.verify_equal(12, len(log.ut_lines), reqids=['SRS-008'])
        # no auto DTS line here
        grp = 0
        pth.ver.verify_equal('00:00.000 ERR  err', log.ut_lines[grp + 0], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 BUG  bug', log.ut_lines[grp + 1], reqids=['SRS-009'])

        # output related - none expected

        # check related
        grp = 2
        pth.ver.verify_equal('00:00.000 ERR  check false', log.ut_lines[grp + 0], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 ERR  check_all false title: False', log.ut_lines[grp + 1], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 ERR     - check_all (line 1)', log.ut_lines[grp + 2], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 ERR     - check_all (line 2)', log.ut_lines[grp + 3], reqids=['SRS-009'])

        # json - none expected

        # excp
        grp = 6
        pth.ver.verify_equal('00:00.000 EXCP division by zero', log.ut_lines[grp + 0], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 EXCP Traceback (most recent call last):', log.ut_lines[grp + 1],
                             reqids=['SRS-009'])
        pth.ver.verify_regex(log.ut_lines[grp + 2], r'00:00.000 EXCP   File .*', reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 EXCP     val = val / 0', log.ut_lines[grp + 3], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 EXCP           ~~~~^~~', log.ut_lines[grp + 4], reqids=['SRS-009'])
        pth.ver.verify_equal('00:00.000 EXCP ZeroDivisionError: division by zero', log.ut_lines[grp + 5],
                             reqids=['SRS-009'])

        # hex - none expected

        # full_dts  none expected

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
