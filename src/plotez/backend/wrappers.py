"""
Created on Mar 07 20:32:48 2026.

Factory functions for the config classes. Every wrapper builds its config through the matching
``<Config>.populate`` (see :func:`_from_params`), so a wrapper and the equivalent dictionary always resolve shorthand
keys the same way, including raising a ``TypeError`` when a parameter is given together with its alias.
"""

from typing import Any, Literal

from plotez.typing import HatchStyle

from ..backend.base_config import PlotEZConfig
from ..configurations import (
    BarPlotConfig,
    ErrorBandConfig,
    ErrorPlotConfig,
    HistogramConfig,
    LinePlotConfig,
    ScatterPlotConfig,
)

__all__ = [
    "bar_plot_configuration",
    "bpc",
    "ebc",
    "epc",
    "error_band_configuration",
    "error_plot_configuration",
    "hgc",
    "histogram_config",
    "line_plot_configuration",
    "lpc",
    "scatter_plot_configuration",
    "spc",
]


def _from_params(config_cls: type[PlotEZConfig], params: dict[str, Any], kwargs: dict[str, Any]):
    """
    Build ``config_cls`` from a wrapper's explicit parameters and its extra keyword arguments.

    Parameters
    ----------
    config_cls :
        The config class whose ``populate`` resolves the shorthand keys.
    params :
        The wrapper's named parameters; the ones left as `None` are dropped.
    kwargs :
        The wrapper's ``**kwargs``, kept as given.

    Returns
    -------
    PlotEZConfig
        An instance of ``config_cls``.

    Raises
    ------
    TypeError
        If a parameter and its alias are both given (e.g. ``c`` in ``params`` and ``color`` in ``kwargs``).
    """
    return config_cls.populate({**{k: v for k, v in params.items() if v is not None}, **kwargs})


def line_plot_configuration(
    c: str | list[str] | None = None,
    lw: float | list[float] | None = None,
    ls: str | list[str] | None = None,
    alpha: float | list[float] | None = None,
    marker: str | list[str] | None = None,
    ms: float | list[float] | None = None,
    mfc: str | list[str] | None = None,
    mec: str | list[str] | None = None,
    mew: float | list[float] | None = None,
    **kwargs,
):
    """
    Create a configuration object for line plots.

    Parameters
    ----------
    c :
        Line color.
    lw :
        Line width.
    ls :
        Line style (e.g., '-', '--', '-.', ':').
    alpha :
        Transparency level (0.0 to 1.0).
    marker :
        Marker style (e.g., 'o', 's', '^').
    ms :
        Marker size.
    mfc :
        Marker face color.
    mec :
        Marker edge color.
    mew :
        Marker-edge width.
    **kwargs :
        Additional keyword arguments passed to the underlying plot function.

    Returns
    -------
    LinePlotConfig
        Configuration object for line plots.

    Raises
    ------
    TypeError
        If a parameter and its full matplotlib name are both given (e.g. ``c`` and ``color``).
    """
    params = {
        "c": c,
        "lw": lw,
        "ls": ls,
        "alpha": alpha,
        "marker": marker,
        "ms": ms,
        "mfc": mfc,
        "mec": mec,
        "mew": mew,
    }
    return _from_params(LinePlotConfig, params, kwargs)


def error_band_configuration(
    c: str | None = None,
    alpha: float = 0.25,
    lw: float | None = None,
    ec: str | None = None,
    ls: str | None = None,
    hatch: HatchStyle | list[HatchStyle] | None = None,
    interpolate: bool | None = None,
    step: str | Literal["pre", "post", "mid"] | None = None,
    **kwargs,
):
    """
    Create a configuration object for error bands.

    Parameters
    ----------
    c :
        Fill color for the error band.
    alpha :
        Transparency level (0.0 to 1.0).
    lw :
        Edge line width.
    ec :
        Edge color.
    ls :
        Edge line style (e.g., '-', '--', '-.', ':').
    hatch :
        Hatching pattern (e.g., '/', '|', '-', '+', 'x').
    interpolate :
        Whether to interpolate the error band.
    step :
        Step mode for the band (e.g., 'pre', 'post', 'mid').
    **kwargs :
        Additional keyword arguments passed to the underlying fill function.

    Returns
    -------
    ErrorBandConfig
        Configuration object for error bands.

    Raises
    ------
    TypeError
        If a parameter and its full matplotlib name are both given (e.g. ``c`` and ``color``).
    """
    params = {
        "c": c,
        "alpha": alpha,
        "lw": lw,
        "ec": ec,
        "ls": ls,
        "hatch": hatch,
        "interpolate": interpolate,
        "step": step,
    }
    return _from_params(ErrorBandConfig, params, kwargs)


def error_plot_configuration(
    c: str | None = None,
    lw: float | None = None,
    ls: str | None = None,
    alpha: float | None = None,
    ecolor: str | None = None,
    elinewidth: float | None = None,
    marker: str | None = None,
    ms: float | None = None,
    mfc: str | None = None,
    mec: str | None = None,
    capsize: float | None = None,
    capthick: float | None = None,
    errorevery: int | tuple | None = None,
    mew: float | None = None,
    **kwargs,
):
    """
    Create a configuration object for error bar plots.

    Parameters
    ----------
    c :
        Line color.
    lw :
        Line width.
    ls :
        Line style (e.g., '-', '--', '-.', ':').
    alpha :
        Transparency level (0.0 to 1.0).
    ecolor :
        Error bar color.
    elinewidth :
        Error bar line width.
    marker :
        Marker style (e.g., 'o', 's', '^').
    ms :
        Marker size.
    mfc :
        Marker face color.
    mec :
        Marker edge color.
    capsize :
        Length of the error bar caps in points.
    capthick :
        Thickness of error bar caps.
    errorevery :
        Draw error bars on a subset of data points.
    mew :
        Marker-edge width.
    **kwargs :
        Additional keyword arguments passed to the underlying errorbar function.

    Returns
    -------
    ErrorPlotConfig
        Configuration object for error bar plots.

    Raises
    ------
    TypeError
        If a parameter and its full matplotlib name are both given (e.g. ``c`` and ``color``).
    """
    params = {
        "c": c,
        "lw": lw,
        "ls": ls,
        "alpha": alpha,
        "ecolor": ecolor,
        "elinewidth": elinewidth,
        "marker": marker,
        "ms": ms,
        "mfc": mfc,
        "mec": mec,
        "mew": mew,
        "capsize": capsize,
        "capthick": capthick,
        "errorevery": errorevery,
    }
    return _from_params(ErrorPlotConfig, params, kwargs)


def scatter_plot_configuration(
    c: str | list[str] | None = None,
    s: float | list[float] | None = None,
    alpha: float | list[float] | None = None,
    marker: str | list[str] | None = None,
    cmap: str | list[str] | None = None,
    ec: str | list[str] | None = None,
    fc: str | list[str] | None = None,
    **kwargs,
):
    """
    Create a configuration object for scatter plots.

    Parameters
    ----------
    c :
        Marker color(s).
    s :
        Marker size(s) in points squared.
    alpha :
        Transparency level (0.0 to 1.0).
    marker :
        Marker style (e.g., 'o', 's', '^').
    cmap :
        Colormap name or object.
    ec :
        Edge color(s).
    fc :
        Face color(s).
    **kwargs :
        Additional keyword arguments passed to the underlying scatter function.

    Returns
    -------
    ScatterPlotConfig
        Configuration object for scatter plots.

    Raises
    ------
    TypeError
        If a parameter and its full matplotlib name are both given (e.g. ``c`` and ``color``).
    """
    params = {"c": c, "s": s, "alpha": alpha, "marker": marker, "cmap": cmap, "ec": ec, "fc": fc}
    return _from_params(ScatterPlotConfig, params, kwargs)


def histogram_config(
    bins: int | None = None,
    density: bool | None = None,
    histtype: str | None = None,
    color: str | None = None,
    alpha: float | None = None,
    edgecolor: str | None = None,
    facecolor: str | None = None,
    linewidth: float | None = None,
    orientation: str | None = None,
    cumulative: bool | None = None,
    hatch: HatchStyle | None = None,
    c: str | None = None,
    ec: str | None = None,
    fc: str | None = None,
    lw: float | None = None,
    **kwargs,
):
    """
    Create a configuration object for histogram plots.

    Parameters
    ----------
    bins :
        Number of histogram bins.
    density :
        If `True`, normalize the histogram to form a probability density.
    histtype :
        Histogram drawing style (e.g., 'bar', 'barstacked', 'step', 'stepfilled').
    color :
        Bar color.
    alpha :
        Transparency level (0.0 to 1.0).
    edgecolor :
        Edge color of the bars.
    facecolor :
        Face color of the bars.
    linewidth :
        Edge line width.
    orientation :
        Orientation of the histogram (e.g., 'vertical', 'horizontal').
    cumulative :
        If `True`, each bin gives the counts in that bin plus all bins for smaller values.
    hatch :
        Hatching pattern (e.g., '/', '|', '-', '+', 'x').
    c :
        Shorthand for ``color`` (plotez shorthand; matplotlib's ``hist`` has no ``c``).
    ec :
        Shorthand for ``edgecolor``.
    fc :
        Shorthand for ``facecolor``.
    lw :
        Shorthand for ``linewidth``.
    **kwargs :
        Additional keyword arguments passed to the underlying histogram function.

    Returns
    -------
    HistogramConfig
        Configuration object for histogram plots.

    Raises
    ------
    TypeError
        If a parameter and its shorthand are both given (e.g. ``edgecolor`` and ``ec``).
    """
    params = {
        "bins": bins,
        "density": density,
        "histtype": histtype,
        "color": color,
        "alpha": alpha,
        "edgecolor": edgecolor,
        "facecolor": facecolor,
        "linewidth": linewidth,
        "orientation": orientation,
        "cumulative": cumulative,
        "hatch": hatch,
        "c": c,
        "ec": ec,
        "fc": fc,
        "lw": lw,
    }
    return _from_params(HistogramConfig, params, kwargs)


def bar_plot_configuration(
    fc: str | list[str] | None = None,
    ec: str | list[str] | None = None,
    lw: float | list[float] | None = None,
    alpha: float | list[float] | None = None,
    width: float | list[float] | None = None,
    align: Literal["center", "edge"] | None = None,
    capsize: float | None = None,
    ecolor: str | None = None,
    hatch: HatchStyle | list[HatchStyle] | None = None,
    c: str | list[str] | None = None,
    **kwargs,
):
    """
    Create a configuration object for bar and horizontal bar plots.

    Parameters
    ----------
    fc :
        Bar face color(s). Stored as ``color``. A list styles each bar individually.
    ec :
        Bar edge color(s). A list styles each bar individually.
    lw :
        Bar edge line width(s). A list styles each bar individually.
    alpha :
        Transparency level (0.0 to 1.0). A list styles each bar individually.
    width :
        Bar width(s) for ``plot_bar``; ``plot_barh`` uses it as the bar height.
        A list styles each bar individually.
    align :
        Alignment of the bars to the category positions, ``'center'`` or ``'edge'``.
    capsize :
        Length of the error-bar caps, in points.
    ecolor :
        Color of the error bars.
    hatch :
        Hatching pattern (e.g., '/', '|', '-', '+', 'x'). A list styles each bar individually.
    c :
        Same as ``fc`` (plotez shorthand; matplotlib's ``bar`` has no ``c``). Give one or the other.
    **kwargs :
        Additional keyword arguments passed to the underlying bar function.

    Returns
    -------
    BarPlotConfig
        Configuration object for bar plots.

    Raises
    ------
    TypeError
        If two names of the same parameter are both given (e.g. ``fc`` and ``color``, or ``c`` and ``fc``).
    """
    params = {
        "c": c,
        "fc": fc,
        "ec": ec,
        "lw": lw,
        "alpha": alpha,
        "width": width,
        "align": align,
        "capsize": capsize,
        "ecolor": ecolor,
        "hatch": hatch,
    }
    return _from_params(BarPlotConfig, params, kwargs)


lpc = line_plot_configuration
epc = error_plot_configuration
ebc = error_band_configuration
spc = scatter_plot_configuration
hgc = histogram_config
bpc = bar_plot_configuration
