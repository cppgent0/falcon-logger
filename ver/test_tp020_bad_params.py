import io
import os
import unittest
from unittest import mock

import pytest
from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp020BadParams(unittest.TestCase):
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
    def test_tp020_invalid_params(self):
        pth.proto.protocol('tp-020', 'invalid params')

        self._check_max_entries()  # pylint: disable=no-value-for-parameter
        self._check_loop_delay()  # pylint: disable=no-value-for-parameter
        self._check_set_format()  # pylint: disable=no-value-for-parameter
        self._check_mode()  # pylint: disable=no-value-for-parameter
        self._check_max_dots()  # pylint: disable=no-value-for-parameter

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_max_entries(self, mock_stdout):
        pth.proto.step('verify max_entries must be greater than 0')
        self._cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger(self.log_path, max_entries=0)
            log.term()  # cleanup if fails to raise excp
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-005'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-005'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal('BUG abort max_entries must be greater than 0', lines[0], reqids=['SRS-005'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_loop_delay(self, mock_stdout):
        pth.proto.step('verify loop_delay must be 0.100 or greater')
        self._cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger(self.log_path, loop_delay=0.00099)
            log.term()  # cleanup if fails to raise excp
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-002'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-002'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal('BUG abort loop_delay must be >= 0.001 seconds', lines[0], reqids=['SRS-002'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_set_format(self, mock_stdout):
        pth.proto.step('verify loop_delay must be 0.100 or greater')
        self._cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger()
            log.set_format('bad_format')
            log.term()  # cleanup if fails to raise excp
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-002'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-002'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal('BUG abort Unknown format: "bad_format", choose "elapsed", "prefix" or "none"', lines[0],
                             reqids=['SRS-002'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_mode(self, mock_stdout):
        pth.proto.step('verify mode')
        self._cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger(mode='bad_mode')
            log.term()  # cleanup if fails to raise excp

        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-011'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-011'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal('BUG abort Unknown mode: "bad_mode", choose "normal", "immediate", "ut", "mock" or "null"',
                             lines[0], reqids=['SRS-011'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_max_dots(self, mock_stdout):
        pth.proto.step('verify set_max_dots')
        self._cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger()
            log.set_max_dots(0)
            log.term()  # cleanup if fails to raise excp

        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-010'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-010'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal('BUG abort max_dots must be greater than 0', lines[0], reqids=['SRS-010'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
