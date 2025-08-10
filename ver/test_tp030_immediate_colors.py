import io
import unittest
from unittest import mock

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp030ImmediateColors(unittest.TestCase):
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
    def test_tp030_immediate_colors(self):
        pth.proto.protocol('tp-030', 'check handling of colors in immediate mode')

        self._check_none_format()  # pylint: disable=no-value-for-parameter
        self._check_prefix_format()  # pylint: disable=no-value-for-parameter
        self._check_elapsed_format()  # pylint: disable=no-value-for-parameter
        self._check_dots()  # pylint: disable=no-value-for-parameter

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_none_format(self, mock_stdout):
        pth.proto.step('verify basic colors are translated correctly in none format')
        log = FalconLogger(mode='immediate')
        log.set_format('none')
        log.line('line green', color='green')
        log.line('line yellow', color='yellow')
        log.line('line red', color='red')
        log.line('line blue', color='blue')
        log.line('line magenta', color='\033[45m')
        log.line('line nocolor')
        log.set_verbose(False)
        log.line('no line')
        log.set_verbose(True)
        log.full_dts(color='green')

        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-016'])
        pth.ver.verify_equal('\033[92mline green\033[0m', lines[0], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[33mline yellow\033[0m', lines[1], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[31mline red\033[0m', lines[2], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[1;36mline blue\033[0m', lines[3], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[45mline magenta\033[0m', lines[4], reqids=['SRS-016'])
        pth.ver.verify_equal('line nocolor', lines[5], reqids=['SRS-016'])
        # no line for verbosity is off
        pth.ver.verify_equal('\033[92mDTS  ', lines[6][:10], reqids=['SRS-016'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_prefix_format(self, mock_stdout):
        pth.proto.step('verify basic colors are translated correctly in prefix format')
        log = FalconLogger(mode='immediate')
        log.set_format('prefix')
        log.ok('line green', color='green')
        log.warn('line yellow', color='yellow')
        log.err('line red', color='red')
        log.highlight('line blue', color='blue')
        log.bug('line magenta', color='\033[45m')
        log.dbg('line nocolor')
        log.set_verbose(False)
        log.raw('no line')
        log.set_verbose(True)
        log.full_dts(color='green')

        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-016'])
        pth.ver.verify_equal('\033[92mOK   line green\033[0m', lines[0], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[33mWARN line yellow\033[0m', lines[1], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[31mERR  line red\033[0m', lines[2], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[1;36m---> line blue\033[0m', lines[3], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[45mBUG  line magenta\033[0m', lines[4], reqids=['SRS-016'])
        pth.ver.verify_equal('DBG  line nocolor', lines[5], reqids=['SRS-016'])
        # no line for verbosity is off
        pth.ver.verify_equal('\033[92mDTS  ', lines[6][:10], reqids=['SRS-016'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_elapsed_format(self, mock_stdout):
        pth.proto.step('verify basic colors are translated correctly in elapsed format')
        log = FalconLogger(mode='immediate')
        log.set_format('elapsed')
        log.ok('line green', color='green')
        log.warn('line yellow', color='yellow')
        log.err('line red', color='red')
        log.highlight('line blue', color='blue')
        log.bug('line magenta', color='\033[45m')
        log.dbg('line nocolor')
        log.set_verbose(False)
        log.raw('no line')
        log.set_verbose(True)
        log.full_dts(color='green')

        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-016'])
        pth.ver.verify_equal('\033[92m00:00.000 OK   line green\033[0m', lines[0], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[33m00:00.000 WARN line yellow\033[0m', lines[1], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[31m00:00.000 ERR  line red\033[0m', lines[2], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[1;36m00:00.000 ---> line blue\033[0m', lines[3], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[45m00:00.000 BUG  line magenta\033[0m', lines[4], reqids=['SRS-016'])
        pth.ver.verify_equal('00:00.000 DBG  line nocolor', lines[5], reqids=['SRS-016'])
        # no line for verbosity is off
        pth.ver.verify_equal('\033[92m          DTS  ', lines[6][:20], reqids=['SRS-016'])

    # --------------------
    @mock.patch('sys.stdout', new_callable=io.StringIO)
    def _check_dots(self, mock_stdout):
        pth.proto.step('verify basic colors are translated correctly for dots')
        log = FalconLogger(mode='immediate')
        log.set_format('none')
        log.set_max_dots(3)
        log.line('before', color='green')
        log.dot(color='red')
        log.dot(color='yellow')
        log.dot(color='green')
        log.dot(color='red')
        log.dot(color='yellow')
        log.dot(color='green')
        log.line('after', color='green')

        lines = mock_stdout.getvalue().splitlines()
        pth.ver.verify_equal(4, len(lines), reqids=['SRS-016'])
        pth.ver.verify_equal('\033[92mbefore\033[0m', lines[0], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[31m.\033[0m\033[33m.\033[0m\033[92m.\033[0m', lines[1], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[31m.\033[0m\033[33m.\033[0m\033[92m.\033[0m', lines[2], reqids=['SRS-016'])
        pth.ver.verify_equal('\033[92mafter\033[0m', lines[3], reqids=['SRS-016'])
