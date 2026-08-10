import io
import os
import unittest
from unittest import mock

from medver_pytest import pth

from src.falcon_logger import FalconLogger
from ver.helpers.helper import helper


# -------------------
class TestTp006BothMode(unittest.TestCase):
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
    def test_tp006_both_mode_stdout_only(self):
        pth.proto.protocol('tp-006', 'both mode')

        self._check_stdout_nofile()  # pylint: disable=no-value-for-parameter
        self._check_stdout_file()  # pylint: disable=no-value-for-parameter
        self._check_stdout_quiet_file()  # pylint: disable=no-value-for-parameter
        self._check_dots_verbose_file()  # pylint: disable=no-value-for-parameter
        self._check_dots_quiet_file()  # pylint: disable=no-value-for-parameter
        self._check_dots_verbose_nofile()  # pylint: disable=no-value-for-parameter
        self._check_dots_quiet_nofile()  # pylint: disable=no-value-for-parameter

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_stdout_nofile(self, mock_stdout):
        pth.proto.step('verify stdout works, no file is created')
        helper.cleanup()
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        log = FalconLogger(mode='both')
        log.set_format('none')
        log.set_verbose(True)
        log.line('stdout works1')
        log.term()
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(1, len(lines))
        pth.ver.verify_equal('stdout works1', lines[0])

        # the file does not exist
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_stdout_file(self, mock_stdout):
        pth.proto.step('verify stdout works, file is created')
        helper.cleanup()
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        log = FalconLogger(mode='both', path=helper.log_path)
        log.set_format('none')
        log.set_verbose(True)
        log.line('stdout works2')
        log.term()

        # the file exists
        pth.ver.verify_true(os.path.isfile(helper.log_path), reqids=['SRS-004'])
        lines = helper.read_log()
        pth.ver.verify_equal(1, len(lines), reqids=['SRS-004'])

        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(1, len(lines))
        pth.ver.verify_equal('stdout works2', lines[0])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_stdout_quiet_file(self, mock_stdout):
        pth.proto.step('verify stdout works, verbose suppressed, file is created')
        helper.cleanup()
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        log = FalconLogger(mode='both', path=helper.log_path)
        log.set_format('none')
        log.set_verbose(False)
        log.line('stdout works3')
        log.term()

        # the file exists
        pth.ver.verify_true(os.path.isfile(helper.log_path), reqids=['SRS-004'])
        lines = helper.read_log()
        pth.ver.verify_equal(1, len(lines), reqids=['SRS-004'])
        pth.ver.verify_equal('stdout works3\n', lines[0])

        # verbosity is false, so stdout should be empty
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(0, len(lines))

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_dots_verbose_file(self, mock_stdout):
        pth.proto.step('verify stdout and file works with dots in verbose mode')
        helper.cleanup()
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        log = FalconLogger(mode='both', path=helper.log_path)
        log.set_format('none')
        log.set_verbose(True)
        log.set_max_dots(2)
        log.dot()
        log.dot()
        log.dot()
        log.term()

        # the file exists
        pth.ver.verify_true(os.path.isfile(helper.log_path), reqids=['SRS-004'])
        lines = helper.read_log()
        pth.ver.verify_equal(2, len(lines), reqids=['SRS-004'])
        pth.ver.verify_equal('..\n', lines[0])
        pth.ver.verify_equal('.', lines[1])

        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(2, len(lines))
        pth.ver.verify_equal('..', lines[0])
        pth.ver.verify_equal('.', lines[1])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_dots_quiet_file(self, mock_stdout):
        pth.proto.step('verify stdout and file works with dots in quiet mode')
        helper.cleanup()
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        log = FalconLogger(mode='both', path=helper.log_path)
        log.set_format('none')
        log.set_verbose(False)
        log.set_max_dots(2)
        log.dot()
        log.dot()
        log.dot()
        log.term()

        # the file exists
        pth.ver.verify_true(os.path.isfile(helper.log_path), reqids=['SRS-004'])
        lines = helper.read_log()
        pth.ver.verify_equal(2, len(lines), reqids=['SRS-004'])
        pth.ver.verify_equal('..\n', lines[0])
        pth.ver.verify_equal('.', lines[1])

        # verbosity is false, so stdout should be empty
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(0, len(lines))

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_dots_verbose_nofile(self, mock_stdout):
        pth.proto.step('verify stdout and file works with dots in verbose mode')
        helper.cleanup()
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        log = FalconLogger(mode='both')  # no file
        log.set_format('none')
        log.set_verbose(True)
        log.set_max_dots(2)
        log.dot()
        log.dot()
        log.dot()
        log.term()

        # the file does not exists
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(2, len(lines))
        pth.ver.verify_equal('..', lines[0])
        pth.ver.verify_equal('.', lines[1])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_dots_quiet_nofile(self, mock_stdout):
        pth.proto.step('verify stdout and file works with dots in quiet mode')
        helper.cleanup()
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        log = FalconLogger(mode='both')  # no file
        log.set_format('none')
        log.set_verbose(False)
        log.set_max_dots(2)
        log.dot()
        log.dot()
        log.dot()
        log.term()

        # the file does not exists
        pth.ver.verify_false(os.path.isfile(helper.log_path), reqids=['SRS-004'])

        # verbosity is false, so stdout should be empty
        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(0, len(lines))
