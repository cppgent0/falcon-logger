import unittest

from medver_pytest import pth

from src.falcon_logger import FalconLogger


# -------------------
class TestTp033UtPrefix(unittest.TestCase):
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
    def test_tp033_ut_user_prefix(self):
        pth.proto.protocol('tp-033', 'check handling of user prefixes in UT mode')

        self._check_none_format()  # pylint: disable=no-value-for-parameter
        self._check_prefix_format()  # pylint: disable=no-value-for-parameter
        self._check_elapsed_format()  # pylint: disable=no-value-for-parameter
        self._check_dots()  # pylint: disable=no-value-for-parameter

    # --------------------
    def _check_none_format(self):
        pth.proto.step('verify user prefixes are placed correctly in none format')
        log = FalconLogger(mode='ut')
        log.set_format('none')
        log.info('line1', pfx='@')
        log.warning('line2', pfx='@@')
        log.error('line3', pfx='@@@')
        log.critical('line4', pfx='@@@@')
        # excp
        try:
            val = 5
            val = val / 0
        except ZeroDivisionError as excp:
            log.exception(excp, pfx='@@@@@', max_lines=2)  # longer than 4
        log.set_verbose(False)
        log.dbg('line6', pfx='@@@@@#')
        log.set_verbose(True)
        log.full_dts(pfx='>')

        lines = log.ut_lines
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('@    line1', lines[0], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   line2', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  line3', lines[2], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ line4', lines[3], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@@ division by zero', lines[4], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@@ Traceback (most recent call last):', lines[5], reqids=['SRS-017'])
        # no line for verbosity is off
        pth.ver.verify_equal('>    DTS  ', lines[6][:10], reqids=['SRS-017'])

    # --------------------
    def _check_prefix_format(self):
        pth.proto.step('verify user prefixes are placed correctly in prefix format')

        log = FalconLogger(mode='ut')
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

        lines = log.ut_lines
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

        log = FalconLogger(mode='ut')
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

        lines = log.ut_lines
        pth.ver.verify_equal(6, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('@    00:00.000      line1', lines[0], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   00:00.000 OK   line2', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  00:00.000 ERR  line3', lines[2], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ 00:00.000 ---> line4', lines[3], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@@ 00:00.000 BUG  line5', lines[4], reqids=['SRS-017'])
        # no line for verbosity is off
        pth.ver.verify_equal('>              DTS  ', lines[5][:20], reqids=['SRS-017'])

    # --------------------
    def _check_dots(self):
        pth.proto.step('verify user prefixes are placed correctly for dots')
        log = FalconLogger(mode='ut')
        log.set_format('none')
        log.line('before', pfx='@@@@')
        log.dot()  # no user prefixes allowed
        log.dot()
        log.dot()
        log.line('after', pfx='@@@@')

        lines = log.ut_lines
        pth.ver.verify_equal(3, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ before', lines[0], reqids=['SRS-017'])
        pth.ver.verify_equal('...', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ after', lines[2], reqids=['SRS-017'])
