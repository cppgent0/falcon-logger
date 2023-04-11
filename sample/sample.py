import argparse
import os
import sys
import time

sys.path.insert(0, os.path.join('fast_logger', 'lib'))

from normal_logger import NormalLogger
from rsyslog_logger import RsyslogLogger
from stdout_logger import StdoutLogger
from fast_logger import FastLogger

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('system')
    args = parser.parse_args()
    # print(args.system)

    if args.system == 'stdout':
        # ubu: 449 436 517
        # win: 567 530 535
        fl = StdoutLogger()
    elif args.system == 'fast':
        # ubu: 1239 1073 1064
        # win: 1053 1197 1077
        # 0.250 delay: 776  764 1015
        fl = FastLogger()
    elif args.system == 'normal':
        # ubu: 3694 3903 4262
        # win: 2618 2550 2718
        fl = NormalLogger()
    elif args.system == 'rsyslog':
        # ubu: 3694 3903 4262
        # win: 2618 2550 2718
        fl = RsyslogLogger()
    else:
        print(f'unknown system: {args.system}, choose stdout, fast, normal')
        sys.exit(1)

    start_time = time.time()
    for i in range(100):
        fl.debug(f'{i}: test')
    fl.term()
    end_time = time.time()
    elapsed = round((end_time - start_time) * 1_000, 1)
    print(f'{args.system}: total time: {elapsed} ms')
