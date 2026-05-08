import time
import unittest

from medver_pytest import pth

from src.falcon_logger import FalconLogger
from ver.helpers.helper import helper


# -------------------
class TestTp018Dot(unittest.TestCase):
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
    def test_tp018_dot(self):
        pth.proto.protocol('tp-018', 'dot')

        self._check_dot_elapsed()
        self._check_multiple_lines()
        self._check_dots_none_format()

    # --------------------
    def _check_dot_elapsed(self):
        pth.proto.step('verify basic dot behaviors')

        helper.cleanup()
        log = FalconLogger(helper.log_path)
        log.set_format('elapsed')
        log.set_verbose(True)
        log.set_max_dots(3)
        log.start('start')
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.start('end')

        log.save()  # redundant; only for coverage
        log.term()

        lines = helper.read_log()
        pth.ver.verify_equal(5, len(lines), reqids=['SRS-007'])
        pth.ver.verify_regex(lines[0], r'\s+DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d', reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ==== start\n', lines[1], reqids=['SRS-007'])
        pth.ver.verify_equal('...\n', lines[2], reqids=['SRS-007'])
        pth.ver.verify_equal('..\n', lines[3], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ==== end\n', lines[4], reqids=['SRS-007'])

    # --------------------
    def _check_multiple_lines(self):
        pth.proto.step('verify dots on multiple lines')

        log = FalconLogger(helper.log_path)
        log.set_format('elapsed')
        log.set_verbose(True)
        log.set_max_dots(3)
        start = time.time()
        log.start('start')
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.start('end')
        end = time.time()

        log.save()  # redundant; only for coverage
        log.term()

        lines = helper.read_log()
        elapsed = end - start
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-007'])
        # ubu faster than 100uS; macos requires 400uS
        pth.ver.verify_lt(elapsed, 0.000400, reqids=['SRS-007'])

    # --------------------
    def _check_dots_none_format(self):
        pth.proto.step('verify dots in format "none"')

        log = FalconLogger(mode='ut')
        log.set_format('none')
        log.set_max_dots(3)
        log.start('start')
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.start('end')

        log.save()  # redundant; only for coverage
        log.term()

        pth.ver.verify_equal(4, len(log.ut_lines), reqids=['SRS-007'])
