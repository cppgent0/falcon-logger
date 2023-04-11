import logging

import sys


class NormalLogger:
    def __init__(self):
        # Gets or creates a logger
        self._logger = logging.getLogger(__name__)

        # set log level
        self._logger.setLevel(logging.DEBUG)

        # formatter = logging.Formatter('%(asctime)s : %(levelname)s : %(name)s : %(message)s')

        file_handler = logging.FileHandler('normal.log')
        # file_handler.setFormatter(formatter)
        self._logger.addHandler(file_handler)

        stdout_handler = logging.StreamHandler(sys.stdout)
        # handler.setFormatter(formatter)
        self._logger.addHandler(stdout_handler)

    def term(self):
        pass

    def debug(self, msg=''):
        self._logger.debug(msg)
