import sys

from .cfg import cfg
from .mode_base_facet import ModeBaseFacet


# --------------------
## holds functions for mode "immediate"
class ModeImmediateFacet(ModeBaseFacet):
    # no term_step2() needed

    # --------------------
    ## save any lines by flushing stdout
    #
    # @return None
    def save(self):
        cfg.flush_all()

    # --------------------
    ## callback function to log a line in immediate mode
    #
    # @param info   the line info
    # @return None
    def log_it(self, info):
        if not info[0] and not info[1]:  # !always_print and !verbose
            return

        line1 = self.format.build_line(info)
        full_line = self.format.add_color_user_pfx(info, line1)
        self._print_line(info, full_line)

    # --------------------
    ## print a line in immediate mode with the given colors and user_prefixes.
    # it is printed to stdout, which is then flushed
    #
    # @param info        the line info
    # @param full_line   the text of the line
    # @return None
    def _print_line(self, info, full_line):
        if info[3] == '.' and info[4] == (None,):
            self._handle_dots(full_line)
        else:
            # last call was a dot, so reset and print a newline ready for the new log line
            self._reset_dots()

            full_line = full_line.replace('←', '\x1b')
            sys.stdout.write(full_line + '\n')
        cfg.flush_all()

    # --------------------
    ## If past max_dots, print a newline. Then print a dot (may have color codes).
    #
    # @param line   dot with or without color codes
    # @return none
    def _handle_dots(self, line):
        if cfg.dots >= cfg.max_dots:
            sys.stdout.write('\n')
            cfg.flush_all()
            cfg.dots = 0

        sys.stdout.write(line)
        cfg.flush_all()
        cfg.dots += 1

    # --------------------
    ## reset the dots count and print a newline as needed
    #
    # @return None
    def _reset_dots(self):
        if cfg.dots != 0:
            sys.stdout.write('\n')
            cfg.flush_all()
            cfg.dots = 0
