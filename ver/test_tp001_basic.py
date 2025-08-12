import io
import os
import time
import unittest
from unittest import mock

import pytest
from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp001Basic(unittest.TestCase):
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
    def test_tp001_basic(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-001', 'basic calls')

        pth.proto.step('verify empty file is created')
        self._cleanup()
        log = FalconLogger(self.log_path)
        print(f'FalconLogger version: {log.version}')
        log.set_format('elapsed')
        log.term()

        # the file exists and it is empty
        pth.ver.verify_true(os.path.isfile(self.log_path), reqids=['SRS-004'])
        lines = self._readlog()
        pth.ver.verify_equal(0, len(lines), reqids=['SRS-004'])

        pth.proto.step('verify DTS and one line in file')
        self._cleanup()
        log = FalconLogger(self.log_path)
        log.set_format('elapsed')
        log.debug('line1')
        log.term()
        # the file exists and it has 2 lines
        pth.ver.verify_true(os.path.isfile(self.log_path), reqids=['SRS-004'])
        lines = self._readlog()
        pth.ver.verify_equal(2, len(lines), reqids=['SRS-004'])
        pth.ver.verify_regex(lines[0], r'\s+DTS ', reqids=['SRS-004'])
        pth.ver.verify_equal('00:00.000 DBG  line1\n', lines[1], reqids=['SRS-004'])

        pth.proto.step('verify line is held for max 1 second in queue')
        self._cleanup()
        log = FalconLogger(self.log_path)
        log.set_format('elapsed')
        log.debug('line2')
        pth.ver.verify_true(os.path.isfile(self.log_path), reqids=['SRS-001'])
        lines1 = self._readlog()
        pth.ver.verify_equal(0, len(lines1), reqids=['SRS-001'])
        time.sleep(1.1)
        lines2 = self._readlog()
        pth.ver.verify_equal(2, len(lines2), reqids=['SRS-001'])
        pth.ver.verify_regex(lines[0], r'\s+DTS ', reqids=['SRS-001'])
        pth.ver.verify_equal('00:00.000 DBG  line2\n', lines2[1], reqids=['SRS-001'])
        log.term()

        self._check_loop_delay()  # pylint: disable=no-value-for-parameter

        pth.proto.step('verify multiple term() are okay')
        self._cleanup()
        log = FalconLogger(self.log_path)
        log.set_format('elapsed')
        log.debug('line3')
        log.term()
        log.term()
        lines3 = self._readlog()
        pth.ver.verify_equal(2, len(lines3), reqids=['SRS-001'])
        pth.ver.verify_regex(lines[0], r'\s+DTS ', reqids=['SRS-001'])
        pth.ver.verify_equal('00:00.000 DBG  line3\n', lines3[1], reqids=['SRS-001'])

        pth.proto.step('verify no lines are okay')
        self._cleanup()
        log = FalconLogger(self.log_path)
        log.set_format('elapsed')
        log.term()
        log.term()
        lines4 = self._readlog()
        pth.ver.verify_equal(0, len(lines4), reqids=['SRS-001'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_loop_delay(self, mock_stdout):
        pth.proto.step('verify line is held for max 1 second in queue')
        self._cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger(self.log_path, loop_delay=0.00099)
            log.term()  # cleanup if fails to raise excp

        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-002'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-002'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal('BUG abort loop_delay must be >= 0.001 seconds', lines[0], reqids=['SRS-002'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
