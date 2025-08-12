import os
import time
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp018Dot(unittest.TestCase):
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
    def test_tp018_dot(self):
        pth.proto.protocol('tp-018', 'dot')

        self._check_dot_elapsed()
        self._check_multiple_lines()
        self._check_dots_none_format()

    # --------------------
    def _check_dot_elapsed(self):
        pth.proto.step('verify basic dot behaviors')

        self._cleanup()
        log = FalconLogger(self.log_path)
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

        lines = self._readlog()
        pth.ver.verify_equal(5, len(lines), reqids=['SRS-007'])
        pth.ver.verify_regex(lines[0], r'\s+DTS  \d\d\d\d/\d\d/\d\d \d\d:\d\d:\d\d\.\d\d\d', reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ==== start\n', lines[1], reqids=['SRS-007'])
        pth.ver.verify_equal('...\n', lines[2], reqids=['SRS-007'])
        pth.ver.verify_equal('..\n', lines[3], reqids=['SRS-007'])
        pth.ver.verify_equal('00:00.000 ==== end\n', lines[4], reqids=['SRS-007'])

    # --------------------
    def _check_multiple_lines(self):
        pth.proto.step('verify dots on multiple lines')

        log = FalconLogger(self.log_path)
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

        lines = self._readlog()
        elapsed = end - start
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-007'])
        # faster than 100uS
        pth.ver.verify_lt(elapsed, 0.000200, reqids=['SRS-007'])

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

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
