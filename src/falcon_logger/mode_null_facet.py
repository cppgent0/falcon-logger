from .cfg import cfg
from .mode_base_facet import ModeBaseFacet


# --------------------
class ModeNullFacet(ModeBaseFacet):
    # no save() needed
    # no term_step2(0 needed

    # --------------------
    ## callback function to log a line in immediate mode
    #
    # @param info   the line info
    # @return None
    def log_it(self, info):  # pylint: disable=unused-argument
        # ignored for null mode
        return

    # --------------------
    ## set the format facet based on the current format selected.
    # ignored in this mode.
    #
    # @return None
    def set_log_it_fn(self, form):
        cfg.log_format = form
