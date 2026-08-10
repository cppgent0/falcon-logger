import sys

from .cfg import cfg
from .mode_base_facet import ModeBaseFacet


# --------------------
## holds functions for mode "both"
class ModeBothFacet(ModeBaseFacet):
    # --------------------
    ## constructor
    def __init__(self):
        super().__init__()

        ## file pointer to destination file or stdout
        if cfg.path is None:
            cfg.fp = None
        else:
            cfg.fp = open(cfg.path, 'w', encoding='UTF-8')  # pylint: disable=consider-using-with

    # --------------------
    ## save any lines by flushing stdout
    #
    # @return None
    def save(self):
        cfg.flush_all()

    # --------------------
    ## close the file if any
    #
    # @return None
    def term_step2(self):
        cfg.close_file()

    # --------------------
    ## callback function to log a line in both mode
    #
    # @param info   the line info
    # @return None
    def log_it(self, info):
        line1 = self.format.build_line(info)
        full_line = self.format.add_color_user_pfx(info, line1)
        self._print_line(info, full_line)

    # --------------------
    ## print a line in both mode with the given colors and user_prefixes.
    # it is printed to stdout, which is then flushed
    #
    # @param info        the line info
    # @param full_line   the text of the line
    # @return None
    def _print_line(self, info, full_line):
        if info[3] == '.' and info[4] == (None,):
            self._handle_dots(info, full_line)
        else:
            # print(f'@@@@ HERE1 info={info} 0={info[0]} 3={info[3]} 4={info[4]} {cfg.verbose} {full_line} ')

            # reset dots if any
            self._reset_dots()

            full_line = full_line.replace('←', '\x1b')
            if info[0] or info[1]:  # always_print or verbose
                sys.stdout.write(full_line + '\n')

            if cfg.fp:
                cfg.fp.write(full_line + '\n')

        cfg.flush_all()

    # --------------------
    ## If past max_dots, print a newline. Then print a dot (may have color codes).
    #
    # @param info        line info
    # @param full_line   dot with or without color codes
    # @return none
    def _handle_dots(self, info, full_line):
        if cfg.dots >= cfg.max_dots:
            self._reset_dots()

        if info[1]:  # is verbose
            sys.stdout.write(full_line)

        if cfg.fp:
            cfg.fp.write(full_line)

        cfg.flush_all()
        cfg.dots += 1

    # --------------------
    ## reset the dots count and print a newline as needed
    #
    # @return None
    def _reset_dots(self):
        if cfg.dots == 0:
            # no dots to reset
            return

        line1 = '\n'
        if cfg.verbose:
            sys.stdout.write(line1)

        if cfg.fp:
            cfg.fp.write(line1)

        cfg.flush_all()
        cfg.dots = 0

    # --------------------
    ## close the file is open (non-null)
    #
    # @return None
    def _close_file_pointer(self):
        # close the file if necessary
        if cfg.fp is not None:  # pragma: no cover
            # coverage: can't be replicated in UTs
            cfg.fp.close()
            cfg.fp = None
