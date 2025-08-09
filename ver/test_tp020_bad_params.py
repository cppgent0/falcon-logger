import os
import unittest

from medver_pytest import pth

from tools import loader

loader.loader_init()

from src.falcon_logger import FalconLogger  # pylint: disable=wrong-import-position # noqa: E402


# -------------------
class TestTp020BadParams(unittest.TestCase):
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
    def test_tp020_invalid_params(self):  # pylint: disable=too-many-statements
        pth.proto.protocol('tp-020', 'invalid params')

        pth.proto.step('verify max_entries must be greater than 0')
        self._cleanup()
        excp_raised = False
        try:
            log = FalconLogger(self.log_path, max_entries=0)
            log.term()  # cleanup if fails to raise excp
        except Exception as excp:  # pylint: disable=broad-exception-caught
            excp_raised = True
            pth.ver.verify_equal('max_entries must be greater than 0', str(excp), reqids=['SRS-005'])
        pth.ver.verify_true(excp_raised, reqids=['SRS-005'])

        pth.proto.step('verify loop_delay must be 0.100 or greater')
        self._cleanup()
        excp_raised = False
        try:
            log = FalconLogger(self.log_path, loop_delay=0.00099)
            log.term()  # cleanup if fails to raise excp
        except Exception as excp:  # pylint: disable=broad-exception-caught
            excp_raised = True
            pth.ver.verify_equal('loop_delay must be >= 0.001 seconds', str(excp), reqids=['SRS-002'])
        pth.ver.verify_true(excp_raised, reqids=['SRS-002'])

        pth.proto.step('verify set_format')
        self._cleanup()
        excp_raised = False
        try:
            log = FalconLogger()
            log.set_format('bad_format')
            log.term()  # cleanup if fails to raise excp
        except Exception as excp:  # pylint: disable=broad-exception-caught
            excp_raised = True
            pth.ver.verify_equal('Unknown format: "bad_format", choose "elapsed", "prefix" or "none"', str(excp),
                                 reqids=['SRS-002'])
        pth.ver.verify_true(excp_raised, reqids=['SRS-002'])

        pth.proto.step('verify mode')
        self._cleanup()
        excp_raised = False
        try:
            log = FalconLogger(mode='bad_mode')
            log.term()  # cleanup if fails to raise excp
        except Exception as excp:  # pylint: disable=broad-exception-caught
            excp_raised = True
            pth.ver.verify_equal('Unknown mode: "bad_mode", choose "normal", "immediate", "ut", "mock" or "null"',
                                 str(excp), reqids=['SRS-011'])
        pth.ver.verify_true(excp_raised, reqids=['SRS-011'])

        pth.proto.step('verify set_max_dots')
        self._cleanup()
        excp_raised = False
        try:
            log = FalconLogger()
            log.set_max_dots(0)
            log.term()  # cleanup if fails to raise excp
        except Exception as excp:  # pylint: disable=broad-exception-caught
            excp_raised = True
            pth.ver.verify_equal('max_dots must be greater than 0', str(excp), reqids=['SRS-010'])
        pth.ver.verify_true(excp_raised, reqids=['SRS-010'])

    # --------------------
    def _cleanup(self):
        if os.path.isfile(self.log_path):
            os.remove(self.log_path)

    # --------------------
    def _readlog(self):
        with open(self.log_path, 'r', encoding='utf-8') as fp:
            lines = fp.readlines()
        return lines
