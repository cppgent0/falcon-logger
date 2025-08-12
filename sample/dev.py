import os
import sys

from src.falcon_logger import FalconLogger


# --------------------
def run(log):
    form = 'none'
    print(f'== format: {form: <10} ====')
    sys.stdout.flush()
    log.set_format(form)
    log.start('ja', 'no user_pfx or color')
    log.highlight('ja', 'no color, has user_pfx', pfx='@@@@')
    log.warn('ja', 'red, has user_pfx', pfx='@@@@', color='red')
    log.save()

    form = 'prefix'
    print(f'== format: {form: <10} ====')
    sys.stdout.flush()
    log.set_format(form)
    log.ok('ja', 'no user_pfx or color')
    log.err('ja', 'no color, has user_pfx', pfx='@@@@')
    log.err('ja', 'red, has user_pfx', pfx='@@@@', color='red')
    log.save()

    form = 'elapsed'
    print(f'== format: {form: <10} ====')
    sys.stdout.flush()
    log.set_format(form)
    log.bug('ja', 'no user_pfx or color')
    log.dbg('ja', 'red, has user_pfx', pfx='@@@@', color='green')
    log.save()

    print(f'== verbose tests: ====')
    sys.stdout.flush()
    log.set_verbose(False)
    log.dbg('ja', '>>>>>SHOULD NOT PRINT<<<<<', pfx='@@@@', color='green')
    log.set_verbose(True)
    log.ok('ja', 'should print', pfx='@@@@', color='green')
    log.save()


# ===
modes = [
    # 'immediate',
    # 'ut',
    # 'null',
    'normal',
]
modes = []
for mode in modes:
    print(f'== {mode: <10} ======================================================================')
    sys.stdout.flush()
    logger = FalconLogger(mode=mode)
    run(logger)
    logger.save()
    logger.term()

    if mode == 'ut':
        for lineno, line in enumerate(logger.ut_lines):
            print(f'ut.{lineno:02d}] {line}')
    else:
        print(f'ut_lines: {len(logger.ut_lines)}  (should be 0)')
    logger.ut_clear()

    print('')

path = os.path.join('out', 'dev.log')
if os.path.isfile(path):
    os.remove(path)
logger = FalconLogger(mode='ut')
# run(logger)
logger.set_format('elapsed')
logger.debug('line1')
logger.dot()
logger.dot()
logger.dot()
logger.debug('line2')
logger.save()
logger.term()

for lineno, line in enumerate(logger.ut_lines):
    print(f'ut.{lineno:02d}] {line}')
