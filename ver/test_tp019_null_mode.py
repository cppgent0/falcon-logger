import os
import unittest

from medver_pytest import pth

from src.falcon_logger import FalconLogger
from ver.helpers.helper import helper


# -------------------
class Testtp019NullMode(unittest.TestCase):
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
    def test_tp019_basic(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-019', 'null mode')

        pth.proto.step('verify null mode generates no files or UT lines')
        helper.cleanup()
        log = FalconLogger(helper.log_path, mode='null')
        log.set_format('elapsed')
        log.set_verbose(True)

        i = 0
        log.start(f'{i}:', 'start')
        log.line(f'{i}:', 'line')
        log.highlight(f'{i}:', 'highlight')
        log.ok(f'{i}:', 'ok')
        log.err(f'{i}:', 'err')
        log.warn(f'{i}:', 'warn')
        log.bug(f'{i}:', 'bug')
        log.dbg(f'{i}:', 'dbg')
        log.raw(f'{i}:', 'raw', 'line')

        # enumerated lines
        log.output(None, f'{i}:', 'output (line none)')
        log.output(21, f'{i}:', 'output (line 21)')
        log.output(22, f'{i}:', 'output (line 22)')
        lines = [f'{i}: num_output (line 1)', f'{i}: num_output (line 2)']
        log.num_output(lines)

        # condition checks lines
        log.check(True, f'{i}:', 'check true')
        log.check(False, f'{i}:', 'check false')
        lines = [f'{i}: check_all (line 1)', f'{i}: check_all (line 2)']
        log.check_all(True, 'check_all true title', lines)
        log.check_all(False, 'check_all false title', lines)

        # json
        info = {
            'key1': ['val1']
        }
        log.json(info, f'{i}:', 'json', 'list')

        # excp
        try:
            val = 5
            val = val / 0
        except ZeroDivisionError as excp:
            log.exception(excp)

        # hex
        val = '\x12\x13\x14'
        log.hex(val, f'{i}:', 'hex 3 bytes')
        val = '\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10\x11\x12'
        log.hex(val, f'{i}:', 'hex 18 bytes')
        val = 'abcd'
        log.hex(val, f'{i}:', 'str 4 chars')
        integer_list = [72, 101, 108, 108, 111]  # ASCII values for "Hello"
        val = bytes(integer_list)
        log.hex(val, f'{i}:', 'bytes 5 ints')

        # dts
        log.full_dts()
        log.dot()

        # standard
        log.debug('debug')
        log.info('info')
        log.warning('warning')
        log.error('error')
        log.critical('critical')

        # ensure does not fail
        log.save()
        # ensure does not fail
        log.term()

        # ensure log is empty
        pth.ver.verify_false(os.path.isfile(helper.log_path))

        # ensure ut_lines contains log lines; no elapsed time or prefix
        pth.ver.verify_equal(0, len(log.ut_lines), reqids=['SRS-012'])
