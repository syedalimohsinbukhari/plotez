"""Tests for how plotting functions resolve their config arguments.

Every ``*_config`` / ``plot_config`` argument accepts a config object, a plain ``dict`` (resolved through the matching
config class's ``populate()``, so shorthand keys work everywhere) or ``None``. Anything else raises a
``ConfigurationError`` naming the argument instead of being silently replaced by the defaults.
"""

import matplotlib.colors as mcolors
import numpy as np
import pytest
from matplotlib.axes import Axes

from plotez import (
    BarPlotConfig,
    ScatterPlotConfig,
    bpc,
    epc,
    lpc,
    n_plotter,
    plot_bar,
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
    spc,
    two_subplots,
)
from plotez.errors import ConfigurationError

X = np.linspace(0, 1, 6)
Y = np.sin(X)


def _line_style(axis, index=0):
    """The properties of a drawn line that the shorthand keys control."""
    line = axis.lines[index]
    return mcolors.to_rgba(line.get_color()), line.get_linewidth(), line.get_linestyle()


class TestPlotConfigDictShorthands:
    """A dict ``plot_config`` resolves shorthand keys like ``populate()`` does, on every entry point."""

    def test_line_shorthands(self, sample_x_data, sample_y_data):
        ax = plot_xy(sample_x_data, sample_y_data, plot_config={"c": "red", "lw": 2.5, "ls": "--"})
        color, width, style = _line_style(ax)
        assert color == mcolors.to_rgba("red")
        assert width == 2.5
        assert style == "--"

    def test_line_dict_matches_config_object(self, sample_x_data, sample_y_data):
        from_dict = plot_xy(sample_x_data, sample_y_data, plot_config={"c": "teal", "lw": 3, "ms": 6, "marker": "o"})
        from_object = plot_xy(sample_x_data, sample_y_data, plot_config=lpc(c="teal", lw=3, ms=6, marker="o"))
        assert _line_style(from_dict) == _line_style(from_object)
        assert from_dict.lines[0].get_markersize() == from_object.lines[0].get_markersize() == 6
        assert from_dict.lines[0].get_marker() == from_object.lines[0].get_marker() == "o"

    def test_full_names_still_work(self, sample_x_data, sample_y_data):
        ax = plot_xy(sample_x_data, sample_y_data, plot_config={"color": "teal", "linewidth": 1.5})
        assert _line_style(ax)[:2] == (mcolors.to_rgba("teal"), 1.5)

    def test_unknown_keys_reach_matplotlib(self, sample_x_data, sample_y_data):
        ax = plot_xy(sample_x_data, sample_y_data, plot_config={"c": "red", "zorder": 7})
        assert ax.lines[0].get_zorder() == 7

    def test_scatter_shorthands(self, sample_x_data, sample_y_data):
        ax = plot_xy(sample_x_data, sample_y_data, is_scatter=True, plot_config={"c": "red", "s": 33, "ec": "black"})
        collection = ax.collections[0]
        assert tuple(collection.get_facecolor()[0][:3]) == mcolors.to_rgb("red")
        assert tuple(collection.get_edgecolor()[0][:3]) == mcolors.to_rgb("black")
        assert list(collection.get_sizes()) == [33]

    def test_scatter_dict_matches_config_object(self, sample_x_data, sample_y_data):
        from_dict = plot_xy(sample_x_data, sample_y_data, is_scatter=True, plot_config={"c": "navy", "s": 12})
        from_object = plot_xy(sample_x_data, sample_y_data, is_scatter=True, plot_config=spc(c="navy", s=12))
        assert np.array_equal(from_dict.collections[0].get_facecolor(), from_object.collections[0].get_facecolor())
        assert list(from_dict.collections[0].get_sizes()) == list(from_object.collections[0].get_sizes())

    def test_dual_axes_per_axis_lists(self, sample_x_data, sample_y_data, sample_y2_data):
        ax1, ax2 = plot_xyy(
            sample_x_data, sample_y_data, sample_y2_data, plot_config={"c": ["red", "blue"], "lw": [1, 3]}
        )
        assert _line_style(ax1)[:2] == (mcolors.to_rgba("red"), 1)
        assert _line_style(ax2)[:2] == (mcolors.to_rgba("blue"), 3)

    def test_plot_with_dual_axes_twin_x(self, sample_x_data, sample_y_data, sample_y2_data):
        ax1, ax2 = plot_with_dual_axes(
            sample_x_data,
            sample_y_data,
            y2_data=sample_y2_data,
            use_twin_x=True,
            plot_config={"c": ["black", "gray"], "ls": [":", "--"]},
        )
        assert _line_style(ax1)[0] == mcolors.to_rgba("black")
        assert _line_style(ax1)[2] == ":"
        assert _line_style(ax2)[0] == mcolors.to_rgba("gray")
        assert _line_style(ax2)[2] == "--"

    def test_plot_xxy(self, sample_x_data, sample_y_data):
        ax1, ax2 = plot_xxy(
            sample_x_data, sample_x_data * 2, sample_y_data, plot_config={"c": ["red", "blue"], "lw": [1, 2]}
        )
        assert _line_style(ax1)[:2] == (mcolors.to_rgba("red"), 1)
        assert _line_style(ax2)[:2] == (mcolors.to_rgba("blue"), 2)

    def test_two_column_file(self, temp_csv_file):
        ax = plot_two_column_file(temp_csv_file, plot_config={"c": "purple", "ls": "--"})
        color, _, style = _line_style(ax)
        assert color == mcolors.to_rgba("purple")
        assert style == "--"

    def test_two_subplots(self, sample_x_data, sample_y_data):
        axs = two_subplots(
            [sample_x_data, sample_x_data],
            [sample_y_data, sample_y_data * 2],
            plot_config={"c": ["red", "blue"], "lw": [1, 4]},
        )
        assert _line_style(axs.flat[0])[:2] == (mcolors.to_rgba("red"), 1)
        assert _line_style(axs.flat[1])[:2] == (mcolors.to_rgba("blue"), 4)

    def test_n_plotter(self, sample_x_data_list, sample_y_data_list):
        axs = n_plotter(
            sample_x_data_list,
            sample_y_data_list,
            n_rows=2,
            n_cols=2,
            plot_config={"c": ["red", "blue", "green", "orange"], "ls": ["-", "--", "-.", ":"]},
        )
        assert [_line_style(ax)[0] for ax in axs.flat] == [
            mcolors.to_rgba(c) for c in ("red", "blue", "green", "orange")
        ]
        assert [_line_style(ax)[2] for ax in axs.flat] == ["-", "--", "-.", ":"]

    def test_shorthand_and_full_name_conflict_raises(self, sample_x_data, sample_y_data):
        with pytest.raises(TypeError, match="Got both 'c' and 'color'"):
            plot_xy(sample_x_data, sample_y_data, plot_config={"c": "red", "color": "blue"})

    def test_scatter_shorthand_and_full_name_conflict_raises(self, sample_x_data, sample_y_data):
        with pytest.raises(TypeError, match="aliases of one another"):
            plot_xy(sample_x_data, sample_y_data, is_scatter=True, plot_config={"c": "red", "color": "blue"})


class TestConfigTypeChecks:
    """A config argument of the wrong type is reported instead of being replaced by the defaults."""

    @pytest.mark.parametrize(
        ("call", "argument", "wrong"),
        [
            pytest.param(lambda **kw: plot_bar(X, Y, **kw), "bar_config", lpc(c="r"), id="bar-lpc"),
            pytest.param(lambda **kw: plot_hist(Y, **kw), "hist_config", bpc(fc="r"), id="hist-bpc"),
            pytest.param(lambda **kw: plot_density(Y, **kw), "hist_config", bpc(fc="r"), id="density-bpc"),
            pytest.param(
                lambda **kw: plot_errorbar(X, Y, y_err=0.1, **kw),
                "errorbar_config",
                lpc(c="r"),
                id="errorbar-lpc",
            ),
            pytest.param(
                lambda **kw: plot_errorband(X, Y, Y - 0.1, Y + 0.1, **kw),
                "band_config",
                lpc(c="r"),
                id="errorband-band-lpc",
            ),
            pytest.param(
                lambda **kw: plot_errorband(X, Y, Y - 0.1, Y + 0.1, **kw),
                "line_config",
                epc(c="r"),
                id="errorband-line-epc",
            ),
            pytest.param(
                lambda **kw: plot_errorband_relative(X, Y, y_upper=0.1, **kw),
                "band_config",
                bpc(fc="r"),
                id="relative-band-bpc",
            ),
        ],
    )
    def test_wrong_config_class_raises(self, call, argument, wrong):
        with pytest.raises(ConfigurationError, match=f"`{argument}` must be"):
            call(**{argument: wrong})

    @pytest.mark.parametrize("junk", ["red", 3, ["red"], (1, 2)])
    def test_non_config_values_raise(self, junk):
        with pytest.raises(ConfigurationError, match="`bar_config` must be a `BarPlotConfig`, a `dict` or `None`"):
            plot_bar(X, Y, bar_config=junk)

    def test_message_names_the_given_type(self):
        with pytest.raises(ConfigurationError, match="got `LinePlotConfig`"):
            plot_bar(X, Y, bar_config=lpc(c="r"))

    def test_n_plotter_line_config_with_scatter_is_accepted(self, sample_x_data_list, sample_y_data_list):
        """Like ``plot_xy``: a line config styles scatter points through the fields the two classes share."""
        axs = n_plotter(
            sample_x_data_list, sample_y_data_list, n_rows=2, n_cols=2, is_scatter=True, plot_config=lpc(c="red")
        )
        assert all(ax.collections for ax in axs.flat)
        assert tuple(axs.flat[0].collections[0].get_facecolor()[0][:3]) == mcolors.to_rgb("red")

    def test_n_plotter_junk_config_with_scatter_raises(self, sample_x_data_list, sample_y_data_list):
        with pytest.raises(ConfigurationError, match="`plot_config` must be a `ScatterPlotConfig`"):
            n_plotter(sample_x_data_list, sample_y_data_list, n_rows=2, n_cols=2, is_scatter=True, plot_config="red")

    def test_n_plotter_scatter_config_without_scatter_raises(self, sample_x_data_list, sample_y_data_list):
        with pytest.raises(ConfigurationError, match="is_scatter"):
            n_plotter(sample_x_data_list, sample_y_data_list, n_rows=2, n_cols=2, plot_config=spc(c="r"))

    @pytest.mark.parametrize("junk", ["red", 3, ["red"]])
    def test_plot_xy_non_config_raises(self, junk, sample_x_data, sample_y_data):
        with pytest.raises(ConfigurationError, match="`plot_config` must be a `LinePlotConfig`"):
            plot_xy(sample_x_data, sample_y_data, plot_config=junk)

    def test_density_non_config_raises(self):
        with pytest.raises(ConfigurationError, match="`hist_config` must be a `HistogramConfig`"):
            plot_density(Y, hist_config="red")

    def test_right_classes_and_none_are_accepted(self, sample_x_data, sample_y_data):
        assert isinstance(plot_bar(X, Y), Axes)
        assert isinstance(plot_bar(X, Y, bar_config=None), Axes)
        assert isinstance(plot_bar(X, Y, bar_config=BarPlotConfig(color="r")), Axes)
        assert isinstance(plot_bar(X, Y, bar_config={"fc": "r"}), Axes)
        assert isinstance(plot_xy(sample_x_data, sample_y_data, plot_config=lpc(c="r")), Axes)
        assert isinstance(
            plot_xy(sample_x_data, sample_y_data, is_scatter=True, plot_config=ScatterPlotConfig(s=5)), Axes
        )

    def test_plot_xy_line_config_with_scatter_is_still_accepted(self, sample_x_data, sample_y_data):
        """``plot_xy`` takes either config class as ``plot_config``; only a ``dict`` depends on ``is_scatter``."""
        ax = plot_xy(sample_x_data, sample_y_data, is_scatter=True, plot_config=lpc(c="r", alpha=0.5))
        assert isinstance(ax, Axes)
