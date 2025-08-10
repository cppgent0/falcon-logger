import os
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class Testtp012UtMode(unittest.TestCase):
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
    def test_tp012_format_none(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-012', 'ut mode with none format')

        pth.proto.step('verify ut mode with none format generates appropriate UT lines')
        self._cleanup()
        log = FalconLogger(self.log_path, mode='ut')
        log.set_format('none')
        log.set_verbose(True)

        i = 0
        log.start(f'{i}:', 'start')
        log.line('line')
        log.highlight('highlight')
        log.ok('ok')
        log.err('err')
        log.warn('warn')
        log.bug('bug')
        log.dbg('dbg')
        log.raw('raw', 'line')

        # enumerated lines
        log.output(None, 'output (line none)')
        log.output(21, 'output (line 21)')
        log.output(22, 'output (line 22)')
        lines = ['num_output (line 1)', 'num_output (line 2)']
        log.num_output(lines)

        # condition checks lines
        log.check(True, 'check true')
        log.check(False, 'check false')
        lines = ['check_all (line 1)', 'check_all (line 2)']
        log.check_all(True, 'check_all true title', lines)
        log.check_all(False, 'check_all false title', lines)

        # json
        info = {
            'key1': ['val1']
        }
        log.json(info, 'json', 'list')

        # excp
        try:
            val = 5
            val = val / 0
        except ZeroDivisionError as excp:
            log.exception(excp)

        # hex
        val = '\x12\x13\x14'
        log.hex(val, 'hex 3 bytes')
        val = '\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E\x0F\x10\x11\x12'
        log.hex(val, 'hex 18 bytes')
        val = 'abcd'
        log.hex(val, 'str 4 chars')
        integer_list = [72, 101, 108, 108, 111]  # ASCII values for "Hello"
        val = bytes(integer_list)
        log.hex(val, 'bytes 5 ints')

        # dts
        log.full_dts()
        log.dot()

        # standard
        log.debug('debug')
        log.info('info')
        log.warning('warning')
        log.error('error')
        log.critical('critical')

        log.set_verbose(False)
        log.dbg('should not show')
        log.set_verbose(True)

        # ensure does not fail, if these are called
        log.save()
        log.term()

        # ensure log is empty
        pth.ver.verify_false(os.path.isfile(self.log_path))

        # ensure ut_lines is empty
        pth.ver.verify_equal(50, len(log.ut_lines), reqids=['SRS-015'])
        # uncomment to debug
        # for posn, line in enumerate(log.ut_lines):
        #     print(f'{posn: >3}] "{line}"')

        grp = 0
        pth.ver.verify_equal('0: start', log.ut_lines[grp + 0], reqids=['SRS-013'])
        pth.ver.verify_equal('line', log.ut_lines[grp + 1], reqids=['SRS-013'])
        pth.ver.verify_equal('highlight', log.ut_lines[grp + 2], reqids=['SRS-013'])
        pth.ver.verify_equal('ok', log.ut_lines[grp + 3], reqids=['SRS-013'])
        pth.ver.verify_equal('err', log.ut_lines[grp + 4], reqids=['SRS-013'])
        pth.ver.verify_equal('warn', log.ut_lines[grp + 5], reqids=['SRS-013'])
        pth.ver.verify_equal('bug', log.ut_lines[grp + 6], reqids=['SRS-013'])
        pth.ver.verify_equal('dbg', log.ut_lines[grp + 7], reqids=['SRS-013'])
        pth.ver.verify_equal('raw line', log.ut_lines[grp + 8], reqids=['SRS-013'])

        grp = 9
        pth.ver.verify_equal('     output (line none)', log.ut_lines[grp + 0], reqids=['SRS-013'])
        pth.ver.verify_equal(' 21] output (line 21)', log.ut_lines[grp + 1], reqids=['SRS-013'])
        pth.ver.verify_equal(' 22] output (line 22)', log.ut_lines[grp + 2], reqids=['SRS-013'])
        pth.ver.verify_equal('  1] num_output (line 1)', log.ut_lines[grp + 3], reqids=['SRS-013'])
        pth.ver.verify_equal('  2] num_output (line 2)', log.ut_lines[grp + 4], reqids=['SRS-013'])

        grp = 14
        pth.ver.verify_equal('check true', log.ut_lines[grp + 0], reqids=['SRS-013'])
        pth.ver.verify_equal('check false', log.ut_lines[grp + 1], reqids=['SRS-013'])
        pth.ver.verify_equal('check_all true title: True', log.ut_lines[grp + 2], reqids=['SRS-013'])
        pth.ver.verify_equal('   - check_all (line 1)', log.ut_lines[grp + 3], reqids=['SRS-013'])
        pth.ver.verify_equal('   - check_all (line 2)', log.ut_lines[grp + 4], reqids=['SRS-013'])
        pth.ver.verify_equal('check_all false title: False', log.ut_lines[grp + 5], reqids=['SRS-013'])
        pth.ver.verify_equal('   - check_all (line 1)', log.ut_lines[grp + 6], reqids=['SRS-013'])
        pth.ver.verify_equal('   - check_all (line 2)', log.ut_lines[grp + 7], reqids=['SRS-013'])

        grp = 22
        pth.ver.verify_equal('json list', log.ut_lines[grp + 0], reqids=['SRS-013'])
        pth.ver.verify_equal('{', log.ut_lines[grp + 1], reqids=['SRS-013'])
        pth.ver.verify_equal('  "key1": [', log.ut_lines[grp + 2], reqids=['SRS-013'])
        pth.ver.verify_equal('    "val1"', log.ut_lines[grp + 3], reqids=['SRS-013'])
        pth.ver.verify_equal('  ]', log.ut_lines[grp + 4], reqids=['SRS-013'])
        pth.ver.verify_equal('}', log.ut_lines[grp + 5], reqids=['SRS-013'])

        grp = 28
        pth.ver.verify_equal('division by zero', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('Traceback (most recent call last):', log.ut_lines[grp + 1], reqids=['SRS-013'])
        pth.ver.verify_regex(log.ut_lines[grp + 2], r'  File .*', reqids=['SRS-013'])
        pth.ver.verify_equal('    val = val / 0', log.ut_lines[grp + 3], reqids=['SRS-013'])
        pth.ver.verify_equal('          ~~~~^~~', log.ut_lines[grp + 4], reqids=['SRS-014'])
        pth.ver.verify_equal('ZeroDivisionError: division by zero', log.ut_lines[grp + 5], reqids=['SRS-013'])

        grp = 34
        pth.ver.verify_equal('hex 3 bytes', log.ut_lines[grp + 0], reqids=['SRS-013'])
        pth.ver.verify_equal('    0 0x00: 12 13 14', log.ut_lines[grp + 1], reqids=['SRS-013'])
        pth.ver.verify_equal('hex 18 bytes', log.ut_lines[grp + 2], reqids=['SRS-013'])
        pth.ver.verify_equal('    0 0x00: 01 02 03 04 05 06 07 08   09 0A 0B 0C 0D 0E 0F 10',
                             log.ut_lines[grp + 3], reqids=['SRS-013'])
        pth.ver.verify_equal('   16 0x10: 11 12', log.ut_lines[grp + 4], reqids=['SRS-013'])
        pth.ver.verify_equal('str 4 chars', log.ut_lines[grp + 5], reqids=['SRS-013'])
        pth.ver.verify_equal('    0 0x00: 61 62 63 64', log.ut_lines[grp + 6], reqids=['SRS-013'])
        pth.ver.verify_equal('bytes 5 ints', log.ut_lines[grp + 7], reqids=['SRS-013'])
        pth.ver.verify_equal('    0 0x00: 48 65 6C 6C 6F', log.ut_lines[grp + 8], reqids=['SRS-013'])

        grp = 43
        pth.ver.verify_equal('DTS  ', log.ut_lines[grp + 0][:5], reqids=['SRS-013'])
        pth.ver.verify_equal('.', log.ut_lines[grp + 1], reqids=['SRS-013'])

        grp = 45
        pth.ver.verify_equal('debug', log.ut_lines[grp + 0], reqids=['SRS-013'])
        pth.ver.verify_equal('info', log.ut_lines[grp + 1], reqids=['SRS-013'])
        pth.ver.verify_equal('warning', log.ut_lines[grp + 2], reqids=['SRS-013'])
        pth.ver.verify_equal('error', log.ut_lines[grp + 3], reqids=['SRS-013'])
        pth.ver.verify_equal('critical', log.ut_lines[grp + 4], reqids=['SRS-013'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
