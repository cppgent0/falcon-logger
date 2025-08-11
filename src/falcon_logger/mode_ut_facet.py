import sys

from .cfg import cfg
from .mode_base_facet import ModeBaseFacet


# --------------------
class ModeUtFacet(ModeBaseFacet):
    # --------------------
    def __init__(self):
        super().__init__()

        ## holds lines during UTs; must be a public attribute
        self._ut_lines = []

    # no save() needed
    # no term_step2(0 needed

    # --------------------
    ## return current set of UT lines
    # @return current set of UT lines
    @property
    def ut_lines(self):
        return self._ut_lines

    # --------------------
    ## clear out current UT lines
    # @return none
    def ut_clear(self):
        self._ut_lines = []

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
            self._handle_immediate_dots(full_line)
        else:
            # last call was a dot, so reset and print a newline ready for the new log line
            self._reset_dots()
            self._ut_lines.append(full_line)

    # --------------------
    ## If past max_dots, print a newline. Then print a dot (may have color codes).
    #
    # @param line   dot with or without color codes
    # @return none
    def _handle_immediate_dots(self, line):
        if self._dots >= cfg.max_dots:
            # TODO fix this
            self._ut_lines.append('')
            self._dots = 0

        # TODO handle this
        print(line, end='')
        sys.stdout.flush()
        self._dots += 1

    # --------------------
    ## reset the dots count and print a newline as needed
    #
    # @return None
    def _reset_dots(self):
        if self._dots != 0:
            # TODO fix this
            self._ut_lines.append('')
            sys.stdout.flush()
            self._dots = 0
