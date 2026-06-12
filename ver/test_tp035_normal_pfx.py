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
        log.start('line1', pfx='@')
        log.line('line2', pfx='@@')
        log.highlight('line3', pfx='@@@')
        log.ok('line4', pfx='@@@@')
        log.err('line5', pfx='@@@@@')  # longer than 4
        log.set_verbose(False)
        log.warn('line6', pfx='@@@@@#')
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
        log.bug('line1', pfx='@')
        log.dbg('line2', pfx='@@')
        log.raw('line3', pfx='@@@')
        log.output(4, 'line4', pfx='@@@@')
        lines = ['lineA', 'lineB']
        log.num_output(lines, pfx='@@@@@')  # longer than 4
        log.set_verbose(False)
        log.dbg('line6', pfx='@@@@@#')
        log.set_verbose(True)
        log.full_dts(pfx='>')
        log.term()

        lines = helper.read_log()
        lines = [s.strip() for s in lines]
        pth.ver.verify_equal(7, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('@    BUG  line1', lines[0], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   DBG  line2', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  line3', lines[2], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@  --    4] line4', lines[3], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@@  --    1] lineA', lines[4], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@@  --    2] lineB', lines[5], reqids=['SRS-017'])
        # no line for verbosity is off
        pth.ver.verify_equal('>    DTS  ', lines[6][:10], reqids=['SRS-017'])

    # --------------------
    def _check_elapsed_format(self):
        pth.proto.step('verify user prefixes are placed correctly in elapsed format')
        helper.cleanup()

        log = FalconLogger(mode='normal', path=helper.log_path)
        log.set_format('elapsed')
        log.check(True, 'line1', pfx='@')
        lines = ['lineA', 'lineB']
        log.check_all(False, 'check lines', lines, pfx='@@')
        j = {'key1': 'value1'}
        log.json(j, pfx='@@@')
        log.hex('\x01\x02\x03', 'line4', pfx='@@@@')
        log.debug('line5', pfx='@@@@@')  # longer than 4
        log.set_verbose(False)
        log.dbg('line6', pfx='@@@@@#')
        log.set_verbose(True)
        log.full_dts(pfx='>')
        log.term()

        lines = helper.read_log()
        lines = [s.strip() for s in lines]
        pth.ver.verify_equal(12, len(lines), reqids=['SRS-017'])
        pth.ver.verify_equal('DTS  ', lines[0][:5], reqids=['SRS-017'])
        pth.ver.verify_equal('@    00:00.000 OK   line1', lines[1], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   00:00.000 ERR  check lines: False', lines[2], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   00:00.000 ERR     - lineA', lines[3], reqids=['SRS-017'])
        pth.ver.verify_equal('@@   00:00.000 ERR     - lineB', lines[4], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  00:00.000  >   {', lines[5], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  00:00.000  >     "key1": "value1"', lines[6], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@  00:00.000  >   }', lines[7], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ 00:00.000      line4', lines[8], reqids=['SRS-017'])
        pth.ver.verify_equal('@@@@ 00:00.000          0 0x00: 01 02 03', lines[9], reqids=['SRS-017'])
        # pth.ver.verify_equal('@@@@@ 00:00.000 DBG  line5', lines[10], reqids=['SRS-017'])
        pth.ver.verify_regex(lines[10], r'@@@@@ 00:00\.00[01] DBG  line5', reqids=['SRS-017'])

        # no line for verbosity is off
        pth.ver.verify_equal('>              DTS  ', lines[11][:20], reqids=['SRS-017'])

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
