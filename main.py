import logging
import queue
import sys
import threading
import time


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


class StdoutLogger:
    def __init__(self):
        pass

    def debug(self, msg=''):
        print(msg)

    def term(self):
        pass


class FastLogger:
    def __init__(self):
        self._queue = queue.Queue()
        self._thread = threading.Thread(target=self._runner)
        self._finished = False
        self._fp = open('fastlogger.log', 'w')
        self._thread.start()
        time.sleep(0.1)

    def debug(self, msg=''):
        self._queue.put(msg)

    def term(self):
        self._finished = True
        self._thread.join(5)

    def _runner(self):
        while not self._finished:
            if self._queue.qsize() < 10:
                time.sleep(0.5)
                continue

            self._save()

        print(f'q: {self._queue.qsize()}')
        self._save()
        self._fp.close()

    def _save(self):
        count = self._queue.qsize()
        while count > 0:
            msg = self._queue.get_nowait()
            print(msg)
            self._fp.write(msg)
            self._fp.write('\n')
            count -= 1
        self._fp.flush()


if __name__ == '__main__':
    system = 'fast'
    if system == 'stdout':
        # 449, 436, 517
        fl = StdoutLogger()
    elif system == 'fast':
        # 1239 1073 1064
        fl = FastLogger()
    else:
        # 3694 3903 4262 4037
        fl = NormalLogger()

    start_time = time.time()
    for i in range(100_000):
        fl.debug(f'{i}: test')
    fl.term()
    end_time = time.time()
    elapsed = round((end_time - start_time) * 1_000, 1)
    print(f'total time: {elapsed} ms')
