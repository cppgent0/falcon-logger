import unittest

from medver_pytest import pth

from src.falcon_logger import FalconLogger
from ver.helpers.helper import helper


# -------------------
class TestTp035NormalPrefix(unittest.TestCase):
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
    def test_tp035_normal_user_prefix(self):
        pth.proto.protocol('tp-035', 'check handling of user prefixes in normal mode')

        self._check_none_format()  # pylint: disable=no-value-for-parameter
        self._check_prefix_format()  # pylint: disable=no-value-for-parameter
        self._check_elapsed_format()  # pylint: disable=no-value-for-parameter
        self._check_dots()  # pylint: disable=no-value-for-parameter

    # --------------------
    def _check_none_format(self):
        pth.proto.step('verify user prefixes are placed correctly in none format')
        helper.cleanup()

        log = FalconLogger(mode='normal', path=helper.log_path)
        log.set_format('none')
        log.line('line1', pfx='@')
        log.ok('line2', pfx='@@')
        log.err('line3', pfx='@@@')
        log.highlight('line4', pfx='@@@@')
        log.bug('line5', pfx='@@@@@')  # longer than 4
        log.set_verbose(False)
        log.dbg('line6', pfx='@@@@@#')
        log.set_verbose(True)
        log.full_dts(pfx='>')
        log.term()

        lines = helper.read_log()
        lines = [s.strip() for s in lines]
        pth.ver.verify_equal(6, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('@    line1', lines[0], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   line2', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  line3', lines[2], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ line4', lines[3], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@@ line5', lines[4], reqids=['SRS-017'])
        # no line for verbosity is off
        pth.ver.verify_equal('>    DTS  ', lines[5][:10], reqids=['SRS-017'])

    # --------------------
    def _check_prefix_format(self):
        pth.proto.step('verify user prefixes are placed correctly in prefix format')
        helper.cleanup()

        log = FalconLogger(mode='normal', path=helper.log_path)
        log.set_format('prefix')
        log.line('line1', pfx='@')
        log.ok('line2', pfx='@@')
        log.err('line3', pfx='@@@')
        log.highlight('line4', pfx='@@@@')
        log.bug('line5', pfx='@@@@@')  # longer than 4
        log.set_verbose(False)
        log.dbg('line6', pfx='@@@@@#')
        log.set_verbose(True)
        log.full_dts(pfx='>')
        log.term()

        lines = helper.read_log()
        lines = [s.strip() for s in lines]
        pth.ver.verify_equal(6, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('@         line1', lines[0], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   OK   line2', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  ERR  line3', lines[2], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ ---> line4', lines[3], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@@ BUG  line5', lines[4], reqids=['SRS-017'])
        # no line for verbosity is off
        pth.ver.verify_equal('>    DTS  ', lines[5][:10], reqids=['SRS-017'])

    # --------------------
    def _check_elapsed_format(self):
        pth.proto.step('verify user prefixes are placed correctly in elapsed format')
        helper.cleanup()

        log = FalconLogger(mode='normal', path=helper.log_path)
        log.set_format('elapsed')
        log.line('line1', pfx='@')
        log.ok('line2', pfx='@@')
        log.err('line3', pfx='@@@')
        log.highlight('line4', pfx='@@@@')
        log.bug('line5', pfx='@@@@@')  # longer than 4
        log.set_verbose(False)
        log.dbg('line6', pfx='@@@@@#')
        log.set_verbose(True)
        log.full_dts(pfx='>')
        log.term()

        lines = helper.read_log()
        lines = [s.strip() for s in lines]
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('>    DTS  ', lines[0][:10], reqids=['SRS-017'])
        pth.ver.verify_equal('@    00:00.000      line1', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   00:00.000 OK   line2', lines[2], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  00:00.000 ERR  line3', lines[3], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ 00:00.000 ---> line4', lines[4], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@@ 00:00.000 BUG  line5', lines[5], reqids=['SRS-017'])
        # no line for verbosity is off
        pth.ver.verify_equal('>              DTS  ', lines[6][:20], reqids=['SRS-017'])

    # --------------------
    def _check_dots(self):
        pth.proto.step('verify user prefixes are placed correctly for dots')
        helper.cleanup()

        log = FalconLogger(mode='normal', path=helper.log_path)
        log.set_format('none')
        log.line('before', pfx='@@@@')
        log.dot()  # no user prefixes allowed
        log.dot()
        log.dot()
        log.line('after', pfx='@@@@')
        log.term()

        lines = helper.read_log()
        lines = [s.strip() for s in lines]
        pth.ver.verify_equal(3, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ before', lines[0], reqids=['SRS-017'])
        pth.ver.verify_equal('...', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ after', lines[2], reqids=['SRS-017'])
