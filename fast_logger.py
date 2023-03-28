import queue
import threading
import time


class FastLogger:
    def __init__(self):
        self._max_count = 10
        self._filename = 'fastlogger.log'
        self._loop_delay = 0.250

        self._queue = queue.Queue()
        self._thread = threading.Thread(target=self._runner)
        self._finished = False
        self._fp = open(self._filename, 'w')
        self._thread.start()
        time.sleep(0.1)

    def debug(self, msg=''):
        self._queue.put(msg)

    def term(self):
        self._finished = True
        self._thread.join(5)

    def _runner(self):
        while not self._finished:
            if self._queue.qsize() < self._max_count:
                time.sleep(self._loop_delay)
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
