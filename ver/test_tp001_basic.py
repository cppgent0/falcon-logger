import os
import time
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp001(unittest.TestCase):
    # --------------------
    @classmethod
    def setUpClass(cls):
        pth.init()

    # -------------------
    def setUp(self):
        print('')
        self.logpath = os.path.join('out', 'ver', 'ver.log')

    # -------------------
    def tearDown(self):
        pass

    # --------------------
    @classmethod
    def tearDownClass(cls):
        pth.term()

    # --------------------
    def test_tp_001_basic(self):
        pth.proto.protocol('tp-001', 'basic calls')

        pth.proto.step('verify empty file is created')
        self._cleanup()
        log = FalconLogger(self.logpath)
        log.term()

        # the file exists and it is enpty
        pth.ver.verify_true(os.path.isfile(self.logpath), reqids=['SRS-004'])
        lines = self._readlog()
        pth.ver.verify_equal(0, len(lines), reqids=['SRS-004'])

        pth.proto.step('verify one line in file')
        self._cleanup()
        log = FalconLogger(self.logpath)
        log.debug('line1')
        log.term()
        # the file exists and it has 1 line
        pth.ver.verify_true(os.path.isfile(self.logpath), reqids=['SRS-004'])
        lines = self._readlog()
        pth.ver.verify_equal(1, len(lines), reqids=['SRS-004'])
        pth.ver.verify_equal('line1\n', lines[0], reqids=['SRS-004'])

        pth.proto.step('verify line is held for max 1 second in queue')
        self._cleanup()
        log = FalconLogger(self.logpath)
        log.debug('line2')
        pth.ver.verify_true(os.path.isfile(self.logpath), reqids=['SRS-001'])
        lines1 = self._readlog()
        pth.ver.verify_equal(0, len(lines1), reqids=['SRS-001'])
        time.sleep(1.1)
        lines2 = self._readlog()
        pth.ver.verify_equal(1, len(lines2), reqids=['SRS-001'])
        pth.ver.verify_equal('line2\n', lines2[0], reqids=['SRS-001'])
        log.term()

        pth.proto.step('verify line is held for max 1 second in queue')
        self._cleanup()
        try:
            log = FalconLogger(self.logpath, loop_delay=0.099)
        except Exception as excp:  # pylint: disable=broad-exception-caught
            pth.ver.verify_equal('loop_delay must be >= 0.100 seconds', str(excp), reqids=['SRS-002'])

    # --------------------
    def test_tp_002_standard(self):
        pth.proto.protocol('tp-002', 'standard calls')

        pth.proto.step('verify all standard logger functions')
        self._cleanup()
        log = FalconLogger(self.logpath)
        try:
            assert False
        except AssertionError as excp:
            log.exception(excp)
        log.debug('debug')
        log.info('info')
        log.warning('warning')
        log.error('error')
        log.critical('critical')
        log.term()

        lines = self._readlog()
        pth.ver.verify_equal(12, len(lines), reqids=['SRS-006'])
        pth.ver.verify_equal('Traceback (most recent call last):\n', lines[0], reqids=['SRS-006'])
        pth.ver.verify_equal('\n', lines[1], reqids=['SRS-006'])
        pth.ver.verify_true(lines[2].startswith('  File '), reqids=['SRS-006'])
        pth.ver.verify_equal('    assert False\n', lines[3], reqids=['SRS-006'])
        pth.ver.verify_equal('\n', lines[4], reqids=['SRS-006'])
        pth.ver.verify_equal('AssertionError: assert False\n', lines[5], reqids=['SRS-006'])
        pth.ver.verify_equal('\n', lines[6], reqids=['SRS-006'])
        pth.ver.verify_equal('debug\n', lines[7], reqids=['SRS-006'])
        pth.ver.verify_equal('info\n', lines[8], reqids=['SRS-006'])
        pth.ver.verify_equal('warning\n', lines[9], reqids=['SRS-006'])
        pth.ver.verify_equal('error\n', lines[10], reqids=['SRS-006'])
        pth.ver.verify_equal('critical\n', lines[11], reqids=['SRS-006'])

    # --------------------
    def test_tp_003_invalid_params(self):
        pth.proto.protocol('tp-003', 'invalid params')

        pth.proto.step('verify max_entries must be greater than 0')
        self._cleanup()
        excp_raised = False
        try:
            FalconLogger(self.logpath, max_entries=0)
        except Exception as excp:  # pylint: disable=broad-exception-caught
            excp_raised = True
            pth.ver.verify_equal('max_entries must be greater than 0', str(excp), reqids=['SRS-005'])
        pth.ver.verify_true(excp_raised, reqids=['SRS-005'])

        pth.proto.step('verify loop_delay must be 0.100 or greater')
        self._cleanup()
        excp_raised = False
        try:
            FalconLogger(self.logpath, loop_delay=0.099)
        except Exception as excp:  # pylint: disable=broad-exception-caught
            excp_raised = True
            pth.ver.verify_equal('loop_delay must be >= 0.100 seconds', str(excp), reqids=['SRS-002'])
        pth.ver.verify_true(excp_raised, reqids=['SRS-002'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.logpath):
            os.remove(self.logpath)

    # --------------------
    def _readlog(self):
        with open(self.logpath, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
