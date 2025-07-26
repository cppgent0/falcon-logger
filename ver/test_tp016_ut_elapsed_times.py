import os
import time
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class Testtp016UtElapsedTimes(unittest.TestCase):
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
    def test_tp016_0format_none(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-016', 'ut mode with elapsed timing of DTS reported')

        pth.proto.step('verify ut mode with elapsed format generates correct elapsed times')
        self._cleanup()
        log = FalconLogger(self.log_path, mode='ut')
        log.set_format('elapsed')
        log.set_verbose(True)

        lineno = 0
        log.ok('ok')
        pth.ver.verify_equal('00:00.000 OK   ok', log.ut_lines[lineno], reqids=['SRS-014'])

        time.sleep(0.025)
        log.err('err')
        lineno += 1
        pth.ver.verify_delta(0.025, tm_to_float(log.ut_lines[lineno][:9]), 0.005, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.025 ERR  err', log.ut_lines[lineno], reqids=['SRS-014'])

        time.sleep(0.010)
        log.line('line')
        lineno += 1
        # these can be off depending on OS
        pth.ver.verify_delta(0.036, tm_to_float(log.ut_lines[lineno][:9]), 0.010, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.036      line', log.ut_lines[lineno], reqids=['SRS-014'])

        time.sleep(0.100)
        log.warn('warn')
        lineno += 1
        pth.ver.verify_delta(0.137, tm_to_float(log.ut_lines[lineno][:9]), 0.035, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.137 WARN warn', log.ut_lines[lineno], reqids=['SRS-014'])

        # simulate an hour going by
        log._start_time = log._start_time - 3600.0  # pylint: disable=protected-access
        log.dbg('dbg')
        lineno += 1
        pth.ver.verify_equal('00:00.000 DBG  dbg', log.ut_lines[lineno], reqids=['SRS-014'])

    # --------------------
    def test_tp016_1normal(self):  # pylint: disable=too-many-statements
        pth.proto.step('verify normal mode with elapsed format generates correct elapsed times')
        self._cleanup()
        log = FalconLogger(self.log_path, max_entries=1, mode='normal')
        log.set_format('elapsed')
        log.set_verbose(True)

        log.ok('ok')
        time.sleep(0.025)
        log.err('err')

        time.sleep(0.010)
        log.line('line')

        time.sleep(0.100)
        log.warn('warn')

        time.sleep(0.100)  # make sure thread catches up
        # simulate an hour going by
        log._start_time = log._start_time - 3600.0  # pylint: disable=protected-access
        log.dbg('dbg')

        log.save()
        log.term()

        lines = self._readlog()
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-007'])
        # uncomment to debug
        # for posn, line in enumerate(lines):
        #     print(f'{posn: >3}] "{line.strip()}"')

        pth.ver.verify_regex(lines[0], r'\s+DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d\n', reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 OK   ok\n', lines[1], reqids=['SRS-007'])
        pth.ver.verify_delta(0.025, tm_to_float(lines[2][:9]), 0.005, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.025 ERR  err\n', lines[2], reqids=['SRS-007'])
        pth.ver.verify_delta(0.035, tm_to_float(lines[3][:9]), 0.007, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.035      line\n', lines[3], reqids=['SRS-007'])
        pth.ver.verify_delta(0.135, tm_to_float(lines[4][:9]), 0.012, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.135 WARN warn\n', lines[4], reqids=['SRS-007'])
        pth.ver.verify_regex(lines[5], r'\s+DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d\n', reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 DBG  dbg\n', lines[6], reqids=['SRS-007'])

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
