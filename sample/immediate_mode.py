import time

from src.falcon_logger import FalconLogger

log = FalconLogger(mode='immediate')
log.set_format('prefix')
log.raw()
log.raw('format: "prefix" from here on ------------')
log.full_dts(color='green')
log.start('prefix1', 'start')
log.line('prefix1', 'no user pfx or color')
log.highlight('prefix1', 'should be normal', pfx='@@@@')
log.ok('prefix1', 'should be green ', color='green', pfx='@@@@')
log.warn('prefix1', 'should be yellow', color='yellow', pfx='@@')
log.err('prefix1', 'should be red   ', color='red', pfx='@@')
log.bug('prefix1', 'should be blue  ', color='blue', pfx='@@')
log.dbg('prefix1 blue again      ', color='blue', pfx='@@')
log.raw('prefix1 blue again      ', color='normal', pfx='@@')
log.output(1, 'line1   ', color='yellow', pfx='@@')
log.output(2, 'line2   ', color='blue', pfx='@@')

lines = ['line1', 'line2']
log.num_output(lines, color='green', pfx='@@@@')
log.check(True, 'prefix check1', color='green', pfx='@@@@')
log.check(False, 'prefix check2', color='red', pfx='@@@@')

lines = ['check_all1', 'check_all2']
log.check_all(True, 'prefix title', lines, color='green', pfx='@@@@')
lines = ['check_all1', 'check_all2']
log.check_all(False, 'prefix title', lines, color='red', pfx='@@@@')

j = {"foo": "bar", "foo2": "bar2"}
log.json(j, 'json1', 'json2', color='blue', pfx='@@@@')
log.hex('\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0A\x0B\x0C\x0D\x0E', 'hex1', 'hex2', color='blue', pfx='@@@@')

log.set_max_dots(5)
for _ in range(4):
    log.dot(color='green')
    log.dot(color='blue')
    log.dot(color='yellow')

log.debug('prefix debug', color='green', pfx='@')
log.info('prefix info', pfx='@')
log.warning('prefix warning', color='yellow')
log.error('prefix error', color='red')
log.critical('prefix critical', color='red')

# excp
try:
    val = 5
    val = val / 0
except ZeroDivisionError as excp:
    log.exception(excp, color='yellow', pfx='@@')
log.full_dts(color='green', pfx='@@@@')

# check no text works, still prints user_pfx
log.line(color='green', pfx='@')
log.line('enter a value:', pfx='@@@@')
log.line('>> ', pfx='@@@@')

log.set_format('elapsed')
log.raw()
log.raw('format: "elapsed" from here on ------------')
log.full_dts(color='green')
log.start('elapsed1', 'start')
log.line('elapsed1', 'no user pfx or color')
log.highlight('elapsed1', 'should be normal', pfx='@@@@')
time.sleep(0.100)
log.ok('elapsed1', 'should be green ', color='green', pfx='@@@@')
log.full_dts(color='green', pfx='@@@@')

log.set_format('none')
log.raw()
log.raw('format: "none" from here on ------------')
log.full_dts(color='green')
log.start('none1', 'start')
log.line('none1', 'no user pfx or color')
log.highlight('none1', 'should be normal', pfx='@@@@')
time.sleep(0.100)
log.ok('none1', 'should be green ', color='green', pfx='@@@@')
log.full_dts(color='green', pfx='@@@@')

log.set_format('prefix')
log.raw()
log.raw('format: "prefix" with other colors ------------')
log.start('black-bg    magenta-txt', color='\033[35m')
log.start('magenta-bg  white-txt  ', color='\033[45m')
log.start('magenta-bg  red-txt    ', color='\033[45m\033[31m')
log.start('magenta-bg  black-txt  ', color='\033[45;30m')

# uncomment for colors
# for code in range(0, 255):
#     log.line(f'all colors: {code} ', color=f'\033[{code}m')
#  0m : normal
#  1m : bright white
#  2m : grey
#  3m : italic
#  4m : underline
#  5m : flashing white
#  6m : flashing italic?
#  7m : black on white bg
#  8m : ?? black on black?
#  9m : struck-out white
# 10m : normal
# 21m : underline - double lines
#    skip
# 30m : black on black (barely visible)
# 31m : red
# 32m : green
# 33m : dark yellow
# 34m : dark blue
# 35m : purple/magenta
# 36m : blue
# 37m : light grey
# 38m : white/normal
# 39m : white/normal
# 40m : white on black bg
# 41m : white on red bg
# 42m : white on green bg
# 43m : white on yellow bg
# 44m : white on blue bg
# 45m : white on purple bg
# 46m : white on light blue bg
# 47m : white on light gray bg
#   skip
# 52m : normal underlined
#   skip
# 90m : dark grey
# 91m : orange
# 92m : green
# 93m : dark yellow
# 94m : dark blue
# 95m : magenta
# 96m : blue
#   skip
# 100m : white on dark grey
# 101m : white on orange
# 102m : white on light green
# 103m : white on dark yellow
# 104m : white on dark blue
# 105m : white on magenta
# 106m : white on light blue
# 107m : white on white?
# skip to 255

# uncomment for colors
# for code in range(0, 255):
#     log.line(f'all colors: {code} ', color=f'\033[1;{code}m')
# these are mostly bright white (bold?) on black; few colors; few bgs

# log.save()  # should be stdout.flush
# log.term()  # should be no-op
