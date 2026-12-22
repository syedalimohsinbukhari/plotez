"""
PlotEZ - Mundane plotting made easy.

A Python library for simplified matplotlib plotting.
"""

import os
import sys
import warnings

from ._plotez_constants import SAVE_DPI, disable_style, enable_style, update_style
from .backend.wrappers import (
    bar_plot_configuration,
    bpc,
    ebc,
    epc,
    error_band_configuration,
    error_plot_configuration,
    hgc,
    histogram_config,
    line_plot_configuration,
    lpc,
    scatter_plot_configuration,
    spc,
)
from .configurations import (
    BarPlotConfig,
    ErrorBandConfig,
    ErrorPlotConfig,
    HistogramConfig,
    LinePlotConfig,
    ScatterPlotConfig,
)
from .plotez import (
    n_plotter,
    plot_bar,
    plot_barh,
    plot_density,
    plot_errorband,
    plot_errorband_relative,
    plot_errorbar,
    plot_hist,
    plot_two_column_file,
    plot_with_dual_axes,
    plot_xxy,
    plot_xy,
    plot_xyy,
    two_subplots,
)
from .version import __version__

# FutureWarning rather than DeprecationWarning: it is meant for end users, so Python shows it by default.
if sys.version_info < (3, 11):
    warnings.warn(
        "plotez 0.5 is the last release series to support Python 3.10; plotez 0.6 will require Python 3.11 or later.",
        FutureWarning,
        stacklevel=2,
    )

# Set PLOTEZ_AUTO_STYLE=1 (or "true"/"yes") before importing plotez to apply its
# rcParams convention on import. Off by default so importing plotez in a larger
# project never silently changes that project's own matplotlib style; call
# `plotez.enable_style()` explicitly if you want plotez's look.
if os.environ.get("PLOTEZ_AUTO_STYLE", "0").strip().lower() in ("1", "true", "yes"):
    update_style()

__all__ = [
    # Plotting functions
    "plot_two_column_file",
    "plot_xy",
    "plot_xyy",
    "plot_xxy",
    "plot_with_dual_axes",
    "two_subplots",
    "n_plotter",
    "plot_bar",
    "plot_errorbar",
    "plot_errorband",
    "plot_errorband_relative",
    "plot_barh",
    "plot_hist",
    "plot_density",
    # Config classes
    "ErrorBandConfig",
    "ErrorPlotConfig",
    "LinePlotConfig",
    "ScatterPlotConfig",
    "HistogramConfig",
    "BarPlotConfig",
    # Convenience / wrapper functions (long-form)
    "line_plot_configuration",
    "error_plot_configuration",
    "error_band_configuration",
    "scatter_plot_configuration",
    "histogram_config",
    "bar_plot_configuration",
    # Convenience / wrapper functions (short aliases)
    "lpc",
    "epc",
    "ebc",
    "spc",
    "hgc",
    "bpc",
    # Style convention
    "update_style",
    "enable_style",
    "disable_style",
    "SAVE_DPI",
    # Version
    "__version__",
]
