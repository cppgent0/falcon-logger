import os
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class Testtp010UtMode(unittest.TestCase):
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
    def test_tp010_format_none(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-010', 'ut mode with elapsed')

        pth.proto.step('verify ut mode with elapsed format generates appropriate UT lines')
        self._cleanup()
        log = FalconLogger(self.log_path, mode='ut')
        log.set_format('elapsed')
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

        # ensure does not fail, if these are called
        log.save()
        log.term()

        # ensure log is empty
        pth.ver.verify_false(os.path.isfile(self.log_path))

        # ensure ut_lines is empty
        pth.ver.verify_equal(50, len(log.ut_lines), reqids=['SRS-014'])
        # uncomment to debug
        # for posn, line in enumerate(log.ut_lines):
        #     print(f'{posn: >3}] "{line}"')

        grp = 0
        pth.ver.verify_equal('00:00.000 ==== 0: start', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000      line', log.ut_lines[grp + 1], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 ---> highlight', log.ut_lines[grp + 2], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 OK   ok', log.ut_lines[grp + 3], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 ERR  err', log.ut_lines[grp + 4], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 WARN warn', log.ut_lines[grp + 5], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 BUG  bug', log.ut_lines[grp + 6], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 DBG  dbg', log.ut_lines[grp + 7], reqids=['SRS-014'])
        pth.ver.verify_equal('raw line', log.ut_lines[grp + 8], reqids=['SRS-014'])

        grp = 9
        pth.ver.verify_equal('00:00.000  --       output (line none)', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  --   21] output (line 21)', log.ut_lines[grp + 1], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  --   22] output (line 22)', log.ut_lines[grp + 2], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  --    1] num_output (line 1)', log.ut_lines[grp + 3], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  --    2] num_output (line 2)', log.ut_lines[grp + 4], reqids=['SRS-014'])

        grp = 14
        pth.ver.verify_equal('00:00.000 OK   check true', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 ERR  check false', log.ut_lines[grp + 1], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 OK   check_all true title: True', log.ut_lines[grp + 2], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 OK      - check_all (line 1)', log.ut_lines[grp + 3], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 OK      - check_all (line 2)', log.ut_lines[grp + 4], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 ERR  check_all false title: False', log.ut_lines[grp + 5], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 ERR     - check_all (line 1)', log.ut_lines[grp + 6], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 ERR     - check_all (line 2)', log.ut_lines[grp + 7], reqids=['SRS-014'])

        grp = 22
        pth.ver.verify_equal('00:00.000      json list', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  >   {', log.ut_lines[grp + 1], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  >     "key1": [', log.ut_lines[grp + 2], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  >       "val1"', log.ut_lines[grp + 3], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  >     ]', log.ut_lines[grp + 4], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000  >   }', log.ut_lines[grp + 5], reqids=['SRS-014'])

        grp = 28
        pth.ver.verify_equal('00:00.000 EXCP division by zero', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 EXCP Traceback (most recent call last):', log.ut_lines[grp + 1], reqids=['SRS-014'])
        pth.ver.verify_regex(log.ut_lines[grp + 2], r'00:00.000 EXCP   File .*', reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 EXCP     val = val / 0', log.ut_lines[grp + 3], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 EXCP           ~~~~^~~', log.ut_lines[grp + 4], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 EXCP ZeroDivisionError: division by zero', log.ut_lines[grp + 5], reqids=['SRS-014'])

        grp = 34
        pth.ver.verify_equal('00:00.000      hex 3 bytes', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000          0 0x00: 12 13 14', log.ut_lines[grp + 1], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000      hex 18 bytes', log.ut_lines[grp + 2], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000          0 0x00: 01 02 03 04 05 06 07 08   09 0A 0B 0C 0D 0E 0F 10',
                             log.ut_lines[grp + 3], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000         16 0x10: 11 12', log.ut_lines[grp + 4], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000      str 4 chars', log.ut_lines[grp + 5], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000          0 0x00: 61 62 63 64', log.ut_lines[grp + 6], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000      bytes 5 ints', log.ut_lines[grp + 7], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000          0 0x00: 48 65 6C 6C 6F', log.ut_lines[grp + 8], reqids=['SRS-014'])

        grp = 43
        # UT doesn't do DTS, but does indicate it is a DTS line
        pth.ver.verify_equal('     DTS', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('.', log.ut_lines[grp + 1], reqids=['SRS-014'])

        grp = 45
        pth.ver.verify_equal('00:00.000 DBG  debug', log.ut_lines[grp + 0], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000      info', log.ut_lines[grp + 1], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 WARN warning', log.ut_lines[grp + 2], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 ERR  error', log.ut_lines[grp + 3], reqids=['SRS-014'])
        pth.ver.verify_equal('00:00.000 CRIT critical', log.ut_lines[grp + 4], reqids=['SRS-014'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
