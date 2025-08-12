import time
import unittest

from medver_pytest import pth

from src.falcon_logger import FalconLogger
from ver.helpers.helper import helper


# -------------------
class Testtp016UtElapsedTimes(unittest.TestCase):
    # --------------------
    @classmethod
    def setUpClass(cls):
        pth.init()

    # -------------------
    def setUp(self):
        print('')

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
        helper.cleanup()
        log = FalconLogger(helper.log_path, mode='ut')
        log.set_format('elapsed')
        log.set_verbose(True)

        lineno = 0
        log.ok('ok')
        pth.ver.verify_equal('00:00.000 OK   ok', log.ut_lines[lineno], reqids=['SRS-014'])

        time.sleep(0.025)
        log.err('err')
        lineno += 1
        pth.ver.verify_delta(0.025, helper.tm_to_float(log.ut_lines[lineno][:9]), 0.005, reqids=['SRS-007'])

        time.sleep(0.010)
        log.line('line')
        lineno += 1
        # these can be off depending on OS
        pth.ver.verify_delta(0.036, helper.tm_to_float(log.ut_lines[lineno][:9]), 0.010, reqids=['SRS-007'])

        time.sleep(0.100)
        log.warn('warn')
        lineno += 1
        pth.ver.verify_delta(0.137, helper.tm_to_float(log.ut_lines[lineno][:9]), 0.035, reqids=['SRS-007'])

        # simulate an hour going by
        log.ut_adjust_time(-3600.0)
        log.dbg('dbg')
        lineno += 1
        pth.ver.verify_equal('00:00.000 DBG  dbg', log.ut_lines[lineno], reqids=['SRS-014'])

    # --------------------
    def test_tp016_1normal(self):  # pylint: disable=too-many-statements
        pth.proto.step('verify normal mode with elapsed format generates correct elapsed times')
        helper.cleanup()
        log = FalconLogger(helper.log_path, max_entries=1, mode='normal')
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
        log.ut_adjust_time(-3600.0)
        log.dbg('dbg')

        log.save()
        log.term()

        lines = helper.read_log()
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-007'])
        # uncomment to debug
        # for posn, line in enumerate(lines):
        #     print(f'{posn: >3}] "{line.strip()}"')

        pth.ver.verify_regex(lines[0], r'\s+DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d\n', reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 OK   ok\n', lines[1], reqids=['SRS-007'])
        pth.ver.verify_delta(0.025, helper.tm_to_float(lines[2][:9]), 0.005, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.025 ERR  err\n', lines[2], reqids=['SRS-007'])
        pth.ver.verify_delta(0.035, helper.tm_to_float(lines[3][:9]), 0.007, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.035      line\n', lines[3], reqids=['SRS-007'])
        pth.ver.verify_delta(0.135, helper.tm_to_float(lines[4][:9]), 0.012, reqids=['SRS-007'])
        # pth.ver.verify_equal('00:00.135 WARN warn\n', lines[4], reqids=['SRS-007'])
        pth.ver.verify_regex(lines[5], r'\s+DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d\n', reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 DBG  dbg\n', lines[6], reqids=['SRS-007'])
