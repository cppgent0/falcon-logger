import os
import sys

from src.falcon_logger import FalconLogger


# --------------------
def run(log):
    log.set_format('none')
    log.start('ja', 'no user_pfx or color')
    log.highlight('ja', 'no color, has user_pfx', pfx='@@@@')
    log.warn('ja', 'red, has user_pfx', pfx='@@@@', color='red')

    log.set_format('prefix')
    log.ok('ja', 'no user_pfx or color')
    log.err('ja', 'no color, has user_pfx', pfx='@@@@')
    log.err('ja', 'red, has user_pfx', pfx='@@@@', color='red')

    log.set_format('elapsed')
    log.bug('ja', 'no user_pfx or color')
    log.dbg('ja', 'red, has user_pfx', pfx='@@@@', color='green')

    log.set_verbose(False)
    log.dbg('ja', '>>>>>SHOULD NOT PRINT<<<<<', pfx='@@@@', color='green')
    log.set_verbose(True)
    log.ok('ja', 'should print', pfx='@@@@', color='green')


# ===
modes = [
    'immediate',
    'ut',
    'null',
    'normal',
]
for mode in modes:
    print(f"== {mode: <10} ======================================================================")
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

logger = FalconLogger(mode='normal', path=os.path.join('out', 'dev.log'))
run(logger)
logger.save()
logger.term()
