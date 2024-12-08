import os
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp001(unittest.TestCase):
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
    def test_tp_002_standard(self):
        pth.proto.protocol('tp-002', 'standard calls')

        pth.proto.step('verify all standard logger functions')
        self._cleanup()
        log = FalconLogger(self.log_path)
        try:
            assert False
        except AssertionError as excp:
            log.exception(excp)
        log.debug('debug')
        log.info('info')
        log.warning('warning')
        log.error('error')
        log.critical('critical')
        log.term()

        lines = self._readlog()
        pth.ver.verify_equal(12, len(lines), reqids=['SRS-006'])
        pth.ver.verify_equal('Traceback (most recent call last):\n', lines[0], reqids=['SRS-006'])
        pth.ver.verify_equal('\n', lines[1], reqids=['SRS-006'])
        pth.ver.verify_true(lines[2].startswith('  File '), reqids=['SRS-006'])
        pth.ver.verify_equal('    assert False\n', lines[3], reqids=['SRS-006'])
        pth.ver.verify_equal('\n', lines[4], reqids=['SRS-006'])
        pth.ver.verify_equal('AssertionError: assert False\n', lines[5], reqids=['SRS-006'])
        pth.ver.verify_equal('\n', lines[6], reqids=['SRS-006'])
        pth.ver.verify_equal('debug\n', lines[7], reqids=['SRS-006'])
        pth.ver.verify_equal('info\n', lines[8], reqids=['SRS-006'])
        pth.ver.verify_equal('warning\n', lines[9], reqids=['SRS-006'])
        pth.ver.verify_equal('error\n', lines[10], reqids=['SRS-006'])
        pth.ver.verify_equal('critical\n', lines[11], reqids=['SRS-006'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
