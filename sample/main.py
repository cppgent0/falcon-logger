import argparse
import os
import sys
import time

from dev_logger import DevLogger
from normal_logger import NormalLogger
from rsyslog_logger import RsyslogLogger
from stdout_logger import StdoutLogger

from src.falcon_logger import FalconLogger


# -------------------
class App:
    # -------------------
    def __init__(self):
        self._system = None
        self._num_lines = 100
        self._all = False
        self._log = None

    # -------------------
    def init(self):
        parser = argparse.ArgumentParser()
        parser.add_argument('system', default='falcon', type=str, nargs='?')
        parser.add_argument('--numlines', default=100, type=int, required=False)
        args = parser.parse_args()

        self._system = args.system
        self._num_lines = args.numlines

        self._all = False
        self._log = None
        if self._system == 'stdout':
            self._log = StdoutLogger()
        elif self._system == 'normal':
            self._log = NormalLogger()
        elif self._system == 'rsyslog':
            self._log = RsyslogLogger()
        elif self._system == 'falcon':
            self._log = FalconLogger(os.path.join('out', 'sample_falcon.log'))
        elif self._system == 'falcon2':
            self._log = FalconLogger(None)
        elif self._system == 'dev':
            self._num_lines = 1
            self._log = DevLogger()
        elif self._system == 'all':
            self._log = FalconLogger()
            self._all = True
        else:
            print(f'unknown system: "{self._system}"; choose one of: stdout, falcon, normal, rsyslog, dev')
            sys.exit(1)

    # -------------------
    def term(self):
        pass

    # -------------------
    def run(self):
        start_time = time.time()
        if self._all:
            self._log_all()
        else:
            self._log_debug_only()

        end_time = time.time()

        if self._log is not None:
            # the falcon logger takes about 150ms to terminate
            self._log.term()

        elapsed = round((end_time - start_time) * 1_000, 1)
        print(f'{self._system}: total time: {elapsed} ms')

    # -------------------
    def _log_debug_only(self):
        for i in range(self._num_lines):
            self._log.debug(f'{i}: test')

    # -------------------
    def _log_all(self):
        # with verbose False, only get: err(), bug(), check(false), check_all(false), error(), critical(), exception()
        # others are suppressed
        self._log.set_verbose(True)
        # prefix  for prefixes, no elapsed time
        # elapsed for prefix and elapsed time
        self._log.set_format('elapsed')
        # max entries in the queue when it is checked
        self._log.set_max_entries(1)
        # how often to check the queue
        self._log.set_loop_delay(0.001)

        cycles = int(self._num_lines / 31)
        if cycles == 0:
            cycles = 1

        # cycles = 0

        for i in range(cycles):
            self._log.start(f'{i}:', 'start')
            self._log.line(f'{i}:', 'line')
            self._log.highlight(f'{i}:', 'highlight')
            self._log.ok(f'{i}:', 'ok')
            self._log.err(f'{i}:', 'err')
            self._log.warn(f'{i}:', 'warn')
            self._log.bug(f'{i}:', 'bug')
            self._log.dbg(f'{i}:', 'dbg')
            self._log.raw(f'{i}', 'raw', 'line')

            # enumerated lines
            self._log.output(21, f'{i}:', 'output (line 21)')
            self._log.output(22, f'{i}:', 'output (line 22)')
            lines = [f'{i}: num_output (line 1)', f'{i}: num_output (line 2)']
            self._log.num_output(lines)

            # condition checks lines
            self._log.check(True, f'{i}:', 'check true')
            self._log.check(False, f'{i}:', 'check false')
            lines = [f'{i}: check_all (line 1)', f'{i}: check_all (line 2)']
            self._log.check_all(True, 'check_all true title', lines)
            self._log.check_all(False, 'check_all false title', lines)

            info = {'key1': ['val1']}
            self._log.json(info, f'{i}:', 'json', 'list')

            val = '\x12\x13\x14'
            self._log.hex(val, f'{i}:', 'hex')

            # compatibility calls; no dts, no prefix
            self._log.debug(f'{i}:', 'debug')
            self._log.info(f'{i}:', 'info')
            self._log.warning(f'{i}:', 'warning')
            self._log.error(f'{i}:', 'error')
            self._log.critical(f'{i}:', 'critical')

            try:
                val = 5
                val = val / 0
            except ZeroDivisionError as excp:
                self._log.exception(excp)

            self._log.full_dts()

        # uncomment to check dts values
        # self._log.start(f'{i}:', 'start')
        # time.sleep(0.250)
        # self._log.start(f'{i}:', 'start + 250ms')
        # time.sleep(0.123)
        # self._log.start(f'{i}:', 'start + 373ms')

        # check if empty line works
        # self._log.debug('before empty line')
        # self._log.debug()
        # self._log.debug('after  empty line')

        # uncomment to test dots
        # self._log.set_max_dots(50)
        # self._log.line('before dots')
        # delay = 0.250
        # for _ in range(100):
        #     self._log.dot()
        #     time.sleep(delay)
        #     self._log.dot()
        #     time.sleep(delay)
        #     self._log.dot()
        #     self._log.dot()
        #     time.sleep(delay)
        #     self._log.dot()
        #     self._log.dot()
        #     time.sleep(delay)
        # self._log.dot()
        # self._log.line('after dots1')
        # time.sleep(delay)
        # self._log.line('after dots2')


# -------------------
def main():
    app = App()
    app.init()
    app.run()
    app.term()


main()
