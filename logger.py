import collections
import datetime
import json
import queue
import re
import sys
import threading
import time

from atmcore import common_global
from atmcore.rolled_file import RolledFile
from atmcore.stdout_wrapper import StdoutWrapper

Line = collections.namedtuple('Line', ['dest', 'dts', 'prefix', 'tag', 'line'])


# -------------------
## logs information in a consistent way
class Logger:
    # --------------------
    ## constructor
    def __init__(self, stdoutw=None):
        ## holds the global test harness object
        self.th = common_global.th
        ## holds the prefix for logging
        self.prefix = 'logger'

        # ---- Private

        ## holds a stdout wrapper for test purposes
        if stdoutw is None:  # pragma: no cover
            # UT coverage: this line is not covered; must use a mock
            self._stdoutw = StdoutWrapper()
        else:
            self._stdoutw = stdoutw

        ## holds the message queue for all incoming message lines to write
        self._msg_queue = queue.Queue()

        ## holds the rolled file to write the log
        # roll the existing logs and open a fresh file
        self._logfile = RolledFile(self.th.cfg.root_name, self.th.cfg.log_ext)
        self._logfile.roll()
        self._logfile.open()

        ## holds a flag indicating the background thread should continue to run
        self._task_run = False
        ## holds the background thread
        self._task = None

        ## holds the time of the last flush to disk that was performed
        self.last_flush = time.time()

        ## indicates if the worker thread has started
        self._worker_started = False

    # -------------------
    ## initialize. Start the background thread
    #
    # @return None
    def init(self):
        self._task_run = True
        self._task = threading.Thread(target=self._worker)
        self._task.daemon = True
        self._task.start()

        # wait for logging to start
        # UT coverage: may or may not execute the sleep()
        while not self._worker_started:  # pragma: no cover
            time.sleep(0.1)

    # --------------------
    ## terminate. Shutdown the backround thread
    #
    # @return None
    def term(self):
        self._task_run = False
        if self._task is not None:
            # because the task_run flag is now false,
            # the thread loop should print this last line and exit (assuming the queue is empty)
            self.ok(self.prefix, 'exiting logger')
            # wait for the queue to be empty as well, this should mean the loop has exited
            # and therefore the thread has exited too
            self.wait_until_empty()
            self._task = None
            self._msg_queue = None

        if self._logfile is not None:
            self.flush()
            self._logfile.close()
            self._logfile = None

    # --------------------
    ## add an item to write the full date-time-stamp to the log
    #
    # @return None
    def full_dts(self):
        self._queue_it('d', '', '', '')

    # -------------------
    ## add an item to write a 'start' message to the log
    #
    # @param prefix    the prefix to use
    # @param args      the message to write
    # @param suppress  True if stdout should be suppressed, False otherwise
    # @return None
    def start(self, prefix, *args, suppress=False):
        if suppress:
            dest = 'f'
        else:
            dest = 'sf'
        self._queue_it(dest, prefix, '====', *args)

    # -------------------
    ## add an item to write an 'ok' message to the log
    #
    # @param prefix  the prefix to use
    # @param args    the message to write
    # @param suppress  True if stdout should be suppressed, False otherwise
    # @return None
    def ok(self, prefix, *args, suppress=False):
        if suppress:
            dest = 'f'
        else:
            dest = 'sf'
        self._queue_it(dest, prefix, 'OK', *args)

    # -------------------
    ## add an item to write an 'err' message to the log
    #
    # @param prefix  the prefix to use
    # @param args    the message to write
    # @return None
    def err(self, prefix, *args):
        # do not suppress errors
        self._queue_it('sf', prefix, 'ERR', *args)

    # -------------------
    ## add an item to write a 'warn' message to the log
    #
    # @param prefix  the prefix to use
    # @param args    the message to write
    # @param suppress  True if stdout should be suppressed, False otherwise
    # @return None
    def warn(self, prefix, *args, suppress=False):
        if suppress:
            dest = 'f'
        else:
            dest = 'sf'
        self._queue_it(dest, prefix, 'WARN', *args)

    # -------------------
    ## add an item to write a 'bug' message to the log
    #
    # @param prefix  the prefix to use
    # @param args    the message to write
    # @return None
    def bug(self, prefix, *args):
        # do not suppress bugs
        self._queue_it('sf', prefix, 'BUG', *args)

    # -------------------
    ## add an item to write a 'line' message to the log
    #
    # @param prefix  the prefix to use
    # @param args    the message to write
    # @return None
    def line(self, prefix, *args):
        self._queue_it('f', prefix, ' ', *args)

    # --------------------
    ## add an item to write a dot to stdout
    #
    # @return None
    def dot(self):
        self._queue_it('x', '', '', '')

    # -------------------
    ## add an item to write a set of 'output' lines to the log
    #
    # @param prefix  the prefix to use
    # @param lines   the output lines to write
    # @param args    the message to write
    # @return None
    def output(self, prefix, lines, *args):
        if args:
            self._queue_it('f', prefix, '  >>', *args)

        if isinstance(lines, str):
            lines = lines.rstrip().splitlines()

        if len(lines) == 1:
            self._queue_it('r', '', '  >>', lines[0].rstrip())
        else:
            for line in lines:
                # don't log progress bar lines
                if not re.search(r'^\[...%\]', line):
                    self._queue_it('r', '', '  >>   ', line.rstrip())

    # -------------------
    ## add an item to write a 'progress' message to the log
    #
    # @param prefix  the prefix to use
    # @param args    the message to write
    # @param suppress  True if stdout should be suppressed, False otherwise
    # @return None
    def progress(self, prefix, *args, suppress=False):
        if suppress:
            dest = 'f'
        else:
            dest = 'sf'
        self._queue_it(dest, prefix, '--  ', *args)

    # -------------------
    ## log the given return code with the given message and tag
    #
    # @param prefix  the prefix to use
    # @param rc      the return code
    # @param msg     the message to print
    # @param tag     (optional) the tag to use (default: 'rc')
    # @return None
    def rc(self, prefix, rc, msg, tag='rc'):
        line = f'{msg}: {tag}={rc}'
        if rc == 0:
            self.ok(prefix, line)
        else:
            self.err(prefix, line)

    # -------------------
    ## add an item to write a 'line' message and a json object to the log
    #
    # @param prefix  the prefix to use
    # @param j       the json object to write
    # @param args    the message to write
    # @return None
    def json(self, prefix, j, *args):
        self._queue_it('f', prefix, ' ', *args)
        for line in json.dumps(j, indent=2).splitlines():
            self._queue_it('r', '', '       ', line)

    # -------------------
    ## add an item to write a 'line' message and a data buffer to the log in hex
    #
    # @param prefix  the prefix to use
    # @param data    the data buffer to write; can be a string or a bytes array
    # @param args    the message to write
    # @return None
    def hex(self, prefix, data, *args):
        self._queue_it('f', prefix, ' ', *args)
        line = '{i:>2} 0x{i:02X}: '.format(i=0)
        if isinstance(data, str):
            data = bytes(data, 'utf-8')

        col = 0
        for i, ch in enumerate(data):
            if col >= 16:
                self._queue_it('r', '', '       ', line)
                col = 0
                line = '{i:>2} 0x{i:02X}: '.format(i=i)

            line += "{:02X}".format(ch)
            col += 1
            if col == 8:
                line += '   '
            else:
                line += ' '

        # print if there's something left over
        self._queue_it('r', '', '       ', line)

    # --------------------
    ## queue an item
    #
    # @param dest    stdout, the file or both
    # @param prefix  the prefix to use
    # @param tag     the tag indicating the type of the log line
    # @param args    the message to write
    # @return None
    def _queue_it(self, dest, prefix, tag, *args):
        msg = ' '.join(map(str, args))
        line = Line(dest, time.time(), prefix, tag, msg)

        if self._msg_queue is None:
            # can't queue it since the task is dead, so write to stdout instead
            self._write_to_stdout(line)
        else:
            self._msg_queue.put(line)

    # --------------------
    ## wait until the queue is empty and then flush the file
    #
    # @return None
    def wait_until_empty(self):
        if self._task is None:
            return

        if self._msg_queue is None:
            return

        while not self._msg_queue.empty():
            time.sleep(0.100)
        self.flush()

    # --------------------
    ## the background thread
    #
    # @return None
    def _worker(self):
        self._worker_started = True
        # write full DTS line to the file
        last_dts = time.time()
        self._write_dts(last_dts)

        last_is_dot = False
        while self._task_run or not self._msg_queue.empty():
            try:
                # if no activity for a second, exit anyway
                line = self._msg_queue.get(True, 1)
            except queue.Empty:
                line = None

            # force the file flush at least every second
            if (time.time() - self.last_flush) >= 1:
                self.flush()

            # nothing to do, go wait again
            if line is None:
                continue

            difftime = line.dts - last_dts

            # dest field:
            #   'd' : print full DTS line to file
            #   's' : stdout
            #   'f' : file
            #   'r' : raw line to file
            #   'x' ; write a '.' to stdout'
            if line.dest.find('x') != -1:
                self._stdoutw.write('.')
                self._stdoutw.flush()
                last_is_dot = True

            if line.dest.find('d') != -1:
                self._write_dts(line.dts)
                last_dts = line.dts

            if line.dest.find('s') != -1:
                self._write_newline_if_last_dot(last_is_dot)
                self._write_to_stdout(line)
                last_is_dot = False

            if line.dest.find('f') != -1:
                self._write_to_file(difftime, line)

            if line.dest.find('r') != -1:
                self._raw_write_to_file(difftime, line)

            self._msg_queue.task_done()

    # --------------------
    ## flush the log file to disk
    #
    # @return None
    def flush(self):
        self._logfile.flush_file()
        sys.stdout.flush()
        self.last_flush = time.time()

    # --------------------
    ## write a newline to stdout if the previous write was '.'
    #
    # @param last_is_dot  flag indicating whether the previous write as a dot
    # @return None
    def _write_newline_if_last_dot(self, last_is_dot):
        if last_is_dot:
            self._stdoutw.print("")
            sys.stdout.flush()

    # --------------------
    ## write the date-time-stamp to the file
    #
    # @param dts   the DTS to write
    # @return None
    def _write_dts(self, dts):
        dtd = datetime.datetime.fromtimestamp(dts)
        self._logfile.writeln("\n-------------------- current time is: {}".format(dtd))

    # --------------------
    ## write a line to the log file
    #
    # @param difftime  the elapsed time since the last write
    # @param  line      the line to write
    # @return None
    def _write_to_file(self, difftime, line):
        # keep the format string here the same as in write_to_stdout
        dtd = self._difftime2timestamp(difftime)
        self._logfile.writeln("{0}: {1: <4} {2:<15}: {3}".format(str(dtd), line.tag, line.prefix, line.line))

    # --------------------
    ## write a raw line (no prefix) to the log file
    # Note: keep the formatting in sync with self._write_to_file
    #
    # @param difftime  the elapsed time since the last write
    # @param  line      the line to write
    # @return None
    def _raw_write_to_file(self, difftime, line):
        dtd = self._difftime2timestamp(difftime)
        self._logfile.writeln("{0}: {1: <4} {2}".format(str(dtd), line.tag, line.line))

    # --------------------
    ## write a line to stdout
    # Note: keep the formatting in sync with self._write_to_file
    #
    # @param  line      the line to write
    # @return None
    def _write_to_stdout(self, line):
        self._stdoutw.print("{0: <4} {1:<15}: {2}".format(line.tag, line.prefix, line.line))
        self._stdoutw.flush()

    # --------------------
    ## convert  difftime (a float) into a timestamp with this format: "0:00"00.000000"
    #
    # @param  difftime    the time difference to format
    # @return None
    def _difftime2timestamp(self, difftime):
        dtd = datetime.timedelta(seconds=difftime)
        # str(timedelta) makes the ".000000" optional if the number of microseconds is 0
        if dtd.microseconds == 0:
            # bump the number of microseconds by 1 to make sure the full string is formatted
            dtd = datetime.timedelta(seconds=(difftime + 0.000001))
        return dtd
