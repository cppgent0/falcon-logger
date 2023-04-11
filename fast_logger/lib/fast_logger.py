import queue
import threading
import time


# TODO add doc
class FastLogger:
    def __init__(self):
        # TODO make these args
        self._filename = 'fastlogger.log'
        self._max_entries = 10
        self._loop_delay = 0.250
        # print every second even if less than max_entries are in the queue
        self._max_count = int(round(1 / self._loop_delay, 1))

        self._queue = queue.Queue()
        self._thread = threading.Thread(target=self._runner)
        self._finished = False
        self._fp = open(self._filename, 'w', encoding='utf-8')
        self._thread.start()
        time.sleep(0.1)

    # TODO add other logger functions
    def debug(self, msg=''):
        self._queue.put(msg)

    def term(self):
        self._finished = True
        self._thread.join(5)

    def _runner(self):
        count = 0
        while not self._finished:
            if count < 4 and self._queue.qsize() < self._max_entries:
                count += 1
                time.sleep(self._loop_delay)
                continue

            count = 0
            self._save()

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
