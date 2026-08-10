import io
import unittest
from unittest import mock

import pytest
from medver_pytest import pth

from src.falcon_logger import FalconLogger
from ver.helpers.helper import helper


# -------------------
class TestTp020BadParams(unittest.TestCase):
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
        helper.cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger(helper.log_path, max_entries=0)
            log.term()  # cleanup if fails to raise excp
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-005'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-005'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal('BUG abort max_entries must be greater than 0', lines[0], reqids=['SRS-005'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_loop_delay(self, mock_stdout):
        pth.proto.step('verify loop_delay must be 0.100 or greater')
        helper.cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger(helper.log_path, loop_delay=0.00099)
            log.term()  # cleanup if fails to raise excp
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-002'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-002'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal('BUG abort loop_delay must be >= 0.001 seconds', lines[0], reqids=['SRS-002'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_set_format(self, _mock_stdout):
        pth.proto.step('verify loop_delay must be 0.100 or greater')
        helper.cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger()
            log.set_format('bad_format')
            log.term()  # cleanup if fails to raise excp
        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-002'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-002'])
        # TODO
        # lines = mock_stdout.getvalue().splitlines()
        # pth.ver.verify_equal(
        #     'BUG abort Unknown format: "bad_format", choose "elapsed", "prefix", "both" or "none"', lines[0], reqids=['SRS-002']
        # )

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_mode(self, mock_stdout):
        pth.proto.step('verify mode')
        helper.cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger(mode='bad_mode')
            log.term()  # cleanup if fails to raise excp

        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-011'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-011'])
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(
            'BUG abort Unknown mode: "bad_mode", choose "normal", "immediate", "ut", "mock" or "null"', lines[0], reqids=['SRS-011']
        )

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_max_dots(self, _mock_stdout):
        pth.proto.step('verify set_max_dots')
        helper.cleanup()

        with pytest.raises(SystemExit) as excp:
            log = FalconLogger()
            log.set_max_dots(0)
            log.term()  # cleanup if fails to raise excp

        pth.ver.verify_equal(SystemExit, excp.type, reqids=['SRS-010'])
        pth.ver.verify_equal(1, excp.value.code, reqids=['SRS-010'])
        # TODO
        # lines = mock_stdout.getvalue().splitlines()
        # pth.ver.verify_equal('BUG abort max_dots must be greater than 0', lines[0], reqids=['SRS-010'])
