import time

from fast_logger import FastLogger
from normal_logger import NormalLogger
from stdout_logger import StdoutLogger

if __name__ == '__main__':
    system = 'fast'
    if system == 'stdout':
        # ubu: 449 436 517
        # win: 567 530 535
        fl = StdoutLogger()
    elif system == 'fast':
        # ubu: 1239 1073 1064
        # win: 1053 1197 1077
        # 0.250 delay: 776  764 1015
        fl = FastLogger()
    else:
        # ubu: 3694 3903 4262
        # win: 2618 2550 2718
        fl = NormalLogger()

    start_time = time.time()
    for i in range(100_000):
        fl.debug(f'{i}: test')
    fl.term()
    end_time = time.time()
    elapsed = round((end_time - start_time) * 1_000, 1)
    print(f'total time: {elapsed} ms')
