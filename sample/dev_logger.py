import os
import sys
from pathlib import Path

from src.falcon_logger import FalconLogger


# --------------------
class DevLogger:
    # --------------------
    def __init__(self):
        # do a clean up
        files = list(Path('out').glob('dev-*.log'))
        for file in files:
            os.remove(file)

    # --------------------
    def term(self):
        pass

    # --------------------
    def debug(self, msg=''):
        modes = [
            #                              stdout  file   thread
            ('normal', 'out-only'),  # _    yes     no     yes
            ('normal', 'file-only'),  # _   no      yes    yes
            ('immediate', 'out-only'),  # _ yes     no     no
            ('both', 'out-only'),  # _      yes     no     no
            ('both', 'both'),  # _          yes     yes    no   use verbose=False
            ('ut', 'out-only'),  # _        no      no     no   ut-lines saved
            ('null', 'out-only'),  # _      no      no     no   no ut-lines
        ]

        for mode, out_mode in modes:
            print(f'== {mode: <10} ======================================================================')
            sys.stdout.flush()

            if out_mode in ['file-only', 'both']:
                path = os.path.join('out', f'dev-{mode}-{out_mode}.log')
            else:
                path = None

            logger = FalconLogger(mode=mode, path=path)
            self.run(logger)
            logger.save()
            logger.term()

            print(f'mode: {mode} ut_lines: {len(logger.ut_lines)} >>>')
            sys.stdout.flush()
            if mode == 'ut':
                for lineno, line in enumerate(logger.ut_lines):
                    print(f'ut.{lineno:02d}] {line}')
            else:
                print(f'ut_lines: {len(logger.ut_lines)}  (should be 0)')
            logger.ut_clear()
            print('<<<')
            print('')
            sys.stdout.flush()

    # --------------------
    def run(self, log):
        format = 'none'
        print(f'== format: {format: <10} ====')
        sys.stdout.flush()
        log.set_format(format)
        log.full_dts(color='red')
        log.start('ja', 'no user_pfx or color')
        log.highlight('ja', 'no color, has user_pfx', pfx='@@@@')
        log.warn('ja', 'red, has user_pfx', pfx='@@@@', color='red')
        log.save()

        format = 'prefix'
        print(f'== format: {format: <10} ====')
        sys.stdout.flush()
        log.set_format(format)
        log.full_dts(color='yellow')
        log.ok('ja', 'no user_pfx or color')
        log.err('ja', 'no color, has user_pfx', pfx='@@@@')
        log.raw('ja', 'yellow, has user_pfx', pfx='@@@@', color='yellow')
        log.save()

        format = 'elapsed'
        print(f'== format: {format: <10} ====')
        sys.stdout.flush()
        log.set_format(format)
        log.full_dts(color='green')
        log.bug('ja', 'no user_pfx or color')
        log.output(None, 'output line1', color='green')
        log.output(1, 'output line2', color='green')
        log.num_output(['output line3', 'output line4'], color='green')
        log.dbg('ja', 'green, has user_pfx', pfx='@@@@', color='green')
        log.save()

        print('== verbose tests: ====')
        sys.stdout.flush()
        log.full_dts(color='blue')
        log.set_verbose(False)
        log.dot()  # should not print
        log.dot()  # should not print
        log.dbg('ja', '>>>>>SHOULD NOT PRINT<<<<<', pfx='@@@@', color='green')
        log.set_verbose(True)
        log.ok('ja', 'blue, should print', pfx='@@@@', color='blue')
        log.save()

        print('== dot tests: ====')
        log.set_max_dots(3)
        log.dbg('line1')
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dot()
        log.dbg('line2')
        log.save()

        log.full_dts(color='\033[1;35m')
        log.line(f'version: {log.version}')
        log.save()
