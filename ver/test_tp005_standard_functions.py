import unittest

from medver_pytest import pth

from src.falcon_logger import FalconLogger
from ver.helpers.helper import helper


# -------------------
class Testtp005StandardFunctions(unittest.TestCase):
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
    def test_tp005_standard(self):
        pth.proto.protocol('tp-005', 'standard calls')

        pth.proto.step('verify all standard logger functions')
        helper.cleanup()
        log = FalconLogger(helper.log_path)
        log.set_format('elapsed')
        log.debug('debug')
        log.info('info')
        log.warning('warning')
        log.error('error')
        log.critical('critical')
        log.term()

        lines = helper.read_log()
        pth.ver.verify_equal(6, len(lines), reqids=['SRS-006'])
        pth.ver.verify_regex(lines[0], r'\s+DTS ', reqids=['SRS-006'])
        pth.ver.verify_equal('00:00.000 DBG  debug\n', lines[1], reqids=['SRS-006'])
        pth.ver.verify_equal('     info\n', lines[2][10:], reqids=['SRS-006'])
        pth.ver.verify_equal('WARN warning\n', lines[3][10:], reqids=['SRS-006'])
        pth.ver.verify_equal('ERR  error\n', lines[4][10:], reqids=['SRS-006'])
        pth.ver.verify_equal('CRIT critical\n', lines[5][10:], reqids=['SRS-006'])
