import os
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class Testtp005StandardFunctions(unittest.TestCase):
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
    def test_tp005_standard(self):
        pth.proto.protocol('tp-005', 'standard calls')

        pth.proto.step('verify all standard logger functions')
        self._cleanup()
        log = FalconLogger(self.log_path)
        log.set_format('elapsed')
        log.debug('debug')
        log.info('info')
        log.warning('warning')
        log.error('error')
        log.critical('critical')
        log.term()

        lines = self._readlog()
        pth.ver.verify_equal(6, len(lines), reqids=['SRS-006'])
        pth.ver.verify_regex(lines[0], r'\s+DTS ', reqids=['SRS-006'])
        pth.ver.verify_equal('00:00.000 DBG  debug\n', lines[1], reqids=['SRS-006'])
        pth.ver.verify_equal('00:00.000      info\n', lines[2], reqids=['SRS-006'])
        pth.ver.verify_equal('00:00.000 WARN warning\n', lines[3], reqids=['SRS-006'])
        pth.ver.verify_equal('00:00.000 ERR  error\n', lines[4], reqids=['SRS-006'])
        pth.ver.verify_equal('00:00.000 CRIT critical\n', lines[5], reqids=['SRS-006'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
