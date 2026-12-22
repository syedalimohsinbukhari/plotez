"""Tests for wrapper/convenience functions."""

import inspect

import matplotlib.colors
import matplotlib.pyplot as plt
import pytest

from plotez import (
    BarPlotConfig,
    ErrorBandConfig,
    ErrorPlotConfig,
    HistogramConfig,
    LinePlotConfig,
    ScatterPlotConfig,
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
    plot_bar,
    plot_barh,
    plot_hist,
    scatter_plot_configuration,
    spc,
)
from plotez.backend.CONSTANTS import (
    BAR_PLOT_ATTRS,
    ERROR_ATTRS,
    ERROR_BAND_ATTRS,
    HIST_ATTRS,
    LINE_ATTRS,
    SCATTER_ATTRS,
)


class TestLinePlotConfiguration:
    """Test the line_plot_configuration wrapper function."""

    def test_lpc_basic_creation(self):
        """Test basic creation with no parameters."""
        config = line_plot_configuration()
        assert isinstance(config, LinePlotConfig)
        assert config.color is None
        assert config.linewidth is None
        assert config.linestyle is None

    def test_lpc_with_all_parameters(self):
        """Test creation with all parameters."""
        config = line_plot_configuration(
            c="red", lw=2.5, ls="--", alpha=0.8, marker="o", ms=8.0, mfc="blue", mec="green", mew=1.5
        )
        assert isinstance(config, LinePlotConfig)
        assert config.color == "red"
        assert config.linewidth == 2.5
        assert config.linestyle == "--"
        assert config.alpha == 0.8
        assert config.marker == "o"
        assert config.markersize == 8.0
        assert config.markerfacecolor == "blue"
        assert config.markeredgecolor == "green"
        assert config.markeredgewidth == 1.5

    def test_lpc_with_sequences(self):
        """Test creation with sequence parameters."""
        config = line_plot_configuration(
            c=["red", "blue", "green"], lw=[1.0, 2.0, 3.0], ls=["-", "--", "-."], alpha=[0.5, 0.7, 0.9]
        )
        assert isinstance(config, LinePlotConfig)
        assert config.color == ["red", "blue", "green"]
        assert config.linewidth == [1.0, 2.0, 3.0]
        assert config.linestyle == ["-", "--", "-."]
        assert config.alpha == [0.5, 0.7, 0.9]

    def test_lpc_with_kwargs(self):
        """Test that extra kwargs are stored in _extra."""
        config = line_plot_configuration(c="red", custom_param="value", another_param=42)
        assert isinstance(config, LinePlotConfig)
        assert config.color == "red"
        assert config._extra == {"custom_param": "value", "another_param": 42}

    def test_lpc_partial_parameters(self):
        """Test creation with only some parameters."""
        config = line_plot_configuration(c="blue", lw=1.5)
        assert isinstance(config, LinePlotConfig)
        assert config.color == "blue"
        assert config.linewidth == 1.5
        assert config.linestyle is None
        assert config.alpha is None


class TestErrorBandConfiguration:
    """Test the error_band_configuration wrapper function."""

    def test_ebc_basic_creation(self):
        """Test basic creation with the default alpha."""
        config = error_band_configuration()
        assert isinstance(config, ErrorBandConfig)
        assert config.alpha == 0.25  # Default value
        assert config.color is None

    def test_ebc_with_all_parameters(self):
        """Test creation with all parameters."""
        config = error_band_configuration(
            c="red", alpha=0.5, lw=2.0, ec="blue", ls="--", hatch="/", interpolate=True, step="pre"
        )
        assert isinstance(config, ErrorBandConfig)
        assert config.color == "red"
        assert config.alpha == 0.5
        assert config.linewidth == 2.0
        assert config.edgecolor == "blue"
        assert config.linestyle == "--"
        assert config.hatch == "/"
        assert config.interpolate is True
        assert config.step == "pre"

    def test_ebc_with_hatch_patterns(self):
        """Test different hatch patterns."""
        patterns = ["/", "\\", "|", "-", "+", "x", "o", "O", ".", "*"]
        for pattern in patterns:
            config = error_band_configuration(hatch=pattern)
            assert isinstance(config, ErrorBandConfig)
            assert config.hatch == pattern

    def test_ebc_with_step_options(self):
        """Test different step options."""
        steps = ["pre", "post", "mid"]
        for step in steps:
            config = error_band_configuration(step=step)
            assert isinstance(config, ErrorBandConfig)
            assert config.step == step

    def test_ebc_with_kwargs(self):
        """Test that extra kwargs are stored in _extra."""
        config = error_band_configuration(c="green", custom_param="test")
        assert isinstance(config, ErrorBandConfig)
        assert config.color == "green"
        assert config._extra == {"custom_param": "test"}

    def test_ebc_default_alpha_override(self):
        """Test that the default alpha can be overridden."""
        config = error_band_configuration(alpha=0.8)
        assert config.alpha == 0.8


class TestErrorPlotConfiguration:
    """Test error_plot_configuration wrapper function."""

    def test_epc_basic_creation(self):
        """Test basic creation with no parameters."""
        config = error_plot_configuration()
        assert isinstance(config, ErrorPlotConfig)
        assert config.color is None
        assert config.ecolor is None

    def test_epc_with_all_parameters(self):
        """Test creation with all parameters."""
        config = error_plot_configuration(
            c="red",
            lw=2.0,
            ls="--",
            alpha=0.7,
            ecolor="blue",
            elinewidth=1.5,
            marker="o",
            ms=6.0,
            mfc="green",
            mec="yellow",
            capsize=5.0,
            capthick=2.0,
            errorevery=2,
        )
        assert isinstance(config, ErrorPlotConfig)
        assert config.color == "red"
        assert config.linewidth == 2.0
        assert config.linestyle == "--"
        assert config.alpha == 0.7
        assert config.ecolor == "blue"
        assert config.elinewidth == 1.5
        assert config.marker == "o"
        assert config.markersize == 6.0
        assert config.markerfacecolor == "green"
        assert config.markeredgecolor == "yellow"
        assert config.capsize == 5.0
        assert config.capthick == 2.0
        assert config.errorevery == 2

    def test_epc_with_errorevery_tuple(self):
        """Test errorevery with tuple parameter."""
        config = error_plot_configuration(errorevery=(0, 5))
        assert isinstance(config, ErrorPlotConfig)
        assert config.errorevery == (0, 5)

    def test_epc_with_kwargs(self):
        """Test that extra kwargs are stored in _extra."""
        config = error_plot_configuration(c="blue", zorder=10, label="test")
        assert isinstance(config, ErrorPlotConfig)
        assert config.color == "blue"
        assert config._extra == {"zorder": 10, "label": "test"}

    def test_epc_partial_parameters(self):
        """Test creation with only error-specific parameters."""
        config = error_plot_configuration(ecolor="red", capsize=4.0)
        assert isinstance(config, ErrorPlotConfig)
        assert config.ecolor == "red"
        assert config.capsize == 4.0
        assert config.color is None
        assert config.marker is None


class TestScatterPlotConfiguration:
    """Test the scatter_plot_configuration wrapper function."""

    def test_spc_basic_creation(self):
        """Test basic creation with no parameters."""
        config = scatter_plot_configuration()
        assert isinstance(config, ScatterPlotConfig)
        assert config.color is None
        assert config.s is None

    def test_spc_with_all_parameters(self):
        """Test creation with all parameters."""
        config = scatter_plot_configuration(
            c="red", s=100.0, alpha=0.6, marker="^", cmap="viridis", ec="blue", fc="green"
        )
        assert isinstance(config, ScatterPlotConfig)
        assert config.color == "red"
        assert config.s == 100.0
        assert config.alpha == 0.6
        assert config.marker == "^"
        assert config.cmap == "viridis"
        assert config.edgecolors == "blue"
        assert config.facecolors == "green"

    def test_spc_with_kwargs(self):
        """Test that extra kwargs are stored in _extra."""
        config = scatter_plot_configuration(c="purple", linewidths=2.0, custom="value")
        assert isinstance(config, ScatterPlotConfig)
        assert config.color == "purple"
        assert config._extra == {"linewidths": 2.0, "custom": "value"}

    def test_spc_with_cmap(self):
        """Test with different colormap names."""
        cmaps = ["viridis", "plasma", "inferno", "magma", "cividis"]
        for cmap in cmaps:
            config = scatter_plot_configuration(cmap=cmap)
            assert isinstance(config, ScatterPlotConfig)
            assert config.cmap == cmap

    def test_spc_partial_parameters(self):
        """Test creation with only some parameters."""
        config = scatter_plot_configuration(s=50.0, marker="x")
        assert isinstance(config, ScatterPlotConfig)
        assert config.s == 50.0
        assert config.marker == "x"
        assert config.color is None


class TestBarPlotConfiguration:
    """Test the bar_plot_configuration wrapper function."""

    def test_bpc_basic_creation(self):
        """Test creation with no parameters leaves every field unset."""
        config = bar_plot_configuration()
        assert isinstance(config, BarPlotConfig)
        assert config.get_dict() == {}

    def test_bpc_with_all_parameters(self):
        """Test that every parameter lands on the matching BarPlotConfig field."""
        config = bar_plot_configuration(
            fc="steelblue",
            ec="black",
            lw=1.5,
            alpha=0.8,
            width=0.6,
            align="edge",
            capsize=4.0,
            ecolor="red",
            hatch="/",
        )
        assert isinstance(config, BarPlotConfig)
        assert config.color == "steelblue"
        assert config.edgecolor == "black"
        assert config.linewidth == 1.5
        assert config.alpha == 0.8
        assert config.width == 0.6
        assert config.align == "edge"
        assert config.capsize == 4.0
        assert config.ecolor == "red"
        assert config.hatch == "/"

    def test_bpc_aliases_match_populate(self):
        """Test that the wrapper and ``BarPlotConfig.populate`` agree on the shorthand keys."""
        from_wrapper = bpc(fc="red", ec="k", lw=2.0)
        from_dict = BarPlotConfig.populate({"fc": "red", "ec": "k", "lw": 2.0})
        assert from_wrapper.get_dict() == from_dict.get_dict()

    def test_bpc_none_parameters_are_omitted(self):
        """Test that unset parameters do not reach matplotlib."""
        config = bpc(fc="red", ec=None)
        assert config.get_dict() == {"color": "red"}

    def test_bpc_zero_values_are_kept(self):
        """Test that falsy but valid values are not treated as unset."""
        config = bpc(lw=0, alpha=0)
        assert config.get_dict() == {"linewidth": 0, "alpha": 0}

    def test_bpc_list_values(self):
        """Test per-bar list styling is stored unchanged."""
        config = bpc(fc=["r", "g", "b"], lw=[1, 2, 3], hatch=["/", "x", "o"])
        assert config.color == ["r", "g", "b"]
        assert config.linewidth == [1, 2, 3]
        assert config.hatch == ["/", "x", "o"]

    def test_bpc_extra_kwargs(self):
        """Test that unknown keyword arguments go to ``_extra``."""
        config = bpc(fc="red", zorder=3, label="bars")
        assert config._extra == {"zorder": 3, "label": "bars"}
        assert config.get_dict() == {"color": "red", "zorder": 3, "label": "bars"}

    def test_bpc_alias_is_same_function(self):
        """Test that bpc references bar_plot_configuration."""
        assert bpc is bar_plot_configuration


class TestBarColorShorthand:
    """Test ``c``, which means the same as ``fc`` for bars."""

    def test_c_is_the_bar_color(self):
        """Test that the wrapper and a dict both resolve ``c`` to ``color``."""
        assert bpc(c="red").get_dict() == {"color": "red"}
        assert BarPlotConfig.populate({"c": ["r", "g"]}).get_dict() == {"color": ["r", "g"]}

    @pytest.mark.parametrize("plot", [plot_bar, plot_barh])
    @pytest.mark.parametrize("config", [bpc(c="red"), {"c": "red"}], ids=["bpc", "dict"])
    def test_c_colors_the_bars(self, plot, config):
        """Test that ``c`` reaches the drawn bars."""
        ax = plot([1, 2], [3, 4], bar_config=config)
        assert [patch.get_facecolor() for patch in ax.patches] == [(1.0, 0.0, 0.0, 1.0)] * 2

    def test_c_with_fc_raises(self):
        """Test that ``c`` and ``fc`` cannot be given together."""
        with pytest.raises(TypeError, match="aliases of one another"):
            bpc(c="red", fc="blue")
        with pytest.raises(TypeError, match="aliases of one another"):
            BarPlotConfig.populate({"c": "red", "fc": "blue"})


class TestBarPlotConfigurationIntegration:
    """Test that bpc output is accepted by the bar plotting functions."""

    X = [1, 2, 3]
    Y = [4, 5, 6]

    def teardown_method(self):
        """Close figures opened by each test."""
        plt.close("all")

    def test_plot_bar_with_bpc(self):
        """Test that plot_bar applies the styling of a bpc config."""
        ax = plot_bar(self.X, self.Y, bar_config=bpc(fc="steelblue", ec="black", lw=2.0, alpha=0.5))
        patch = ax.patches[0]
        assert patch.get_linewidth() == 2.0
        assert patch.get_alpha() == 0.5
        assert patch.get_edgecolor()[:3] == matplotlib.colors.to_rgb("black")

    def test_plot_barh_with_bpc(self):
        """Test that plot_barh accepts a bpc config."""
        ax = plot_barh(self.X, self.Y, bar_config=bpc(fc="tomato", width=0.4))
        assert len(ax.patches) == len(self.X)
        assert ax.patches[0].get_height() == pytest.approx(0.4)

    def test_plot_barh_with_per_bar_width(self):
        """Test that a list-valued bpc ``width`` becomes the per-bar height in plot_barh."""
        ax = plot_barh(self.X, self.Y, bar_config=bpc(width=[0.2, 0.4, 0.6]))
        assert [patch.get_height() for patch in ax.patches] == pytest.approx([0.2, 0.4, 0.6])

    def test_plot_bar_width_is_still_the_bar_width(self):
        """Test that ``width`` keeps its meaning in plot_bar."""
        ax = plot_bar(self.X, self.Y, bar_config=bpc(width=0.3))
        assert ax.patches[0].get_width() == pytest.approx(0.3)

    def test_plot_bar_with_per_bar_bpc(self):
        """Test that list-valued bpc styling is applied bar by bar."""
        ax = plot_bar(self.X, self.Y, bar_config=bpc(fc=["red", "green", "blue"]))
        colors = [patch.get_facecolor()[:3] for patch in ax.patches]
        assert colors == [matplotlib.colors.to_rgb(c) for c in ("red", "green", "blue")]

    def test_bpc_equivalent_to_dict_config(self):
        """Test that bpc and the equivalent dict give the same bars."""
        ax1 = plot_bar(self.X, self.Y, bar_config=bpc(fc="red", ec="k", lw=1.0))
        ax2 = plot_bar(self.X, self.Y, bar_config={"fc": "red", "ec": "k", "lw": 1.0})
        for p1, p2 in zip(ax1.patches, ax2.patches):
            assert p1.get_facecolor() == p2.get_facecolor()
            assert p1.get_edgecolor() == p2.get_edgecolor()
            assert p1.get_linewidth() == p2.get_linewidth()


class TestHistogramConfiguration:
    """Test the histogram_config wrapper and its shorthand keys (matplotlib's ``ec``, ``fc``, ``lw``, plus ``c``)."""

    DATA = [1.0, 2.0, 2.0, 3.0, 3.0, 3.0, 4.0, 4.0, 5.0]

    def teardown_method(self):
        """Close figures opened by each test."""
        plt.close("all")

    def test_hgc_shorthands_resolve_to_fields(self):
        """Test that each shorthand lands on the matching HistogramConfig field."""
        config = hgc(c="steelblue", ec="white", fc="navy", lw=2.0)
        assert isinstance(config, HistogramConfig)
        assert config.color == "steelblue"
        assert config.edgecolor == "white"
        assert config.facecolor == "navy"
        assert config.linewidth == 2.0
        assert config._extra == {}

    def test_hgc_full_names_still_work(self):
        """Test that the full parameter names are unchanged."""
        config = hgc(bins=10, density=True, color="r", edgecolor="k", facecolor="g", linewidth=1.0, hatch="/")
        assert config.get_dict() == {
            "bins": 10,
            "density": True,
            "color": "r",
            "edgecolor": "k",
            "facecolor": "g",
            "linewidth": 1.0,
            "hatch": "/",
        }

    def test_hgc_matches_populate(self):
        """Test that the wrapper and ``HistogramConfig.populate`` resolve the same keys the same way."""
        params = {"bins": 20, "c": "red", "ec": "k", "fc": "gold", "lw": 1.5, "rwidth": 0.8}
        assert hgc(**params).get_dict() == HistogramConfig.populate(params).get_dict()

    def test_hgc_positional_arguments_unchanged(self):
        """Test that the original positional order (bins, density, ...) still works."""
        config = hgc(10, True, "step", "r", 0.5)
        assert config.get_dict() == {"bins": 10, "density": True, "histtype": "step", "color": "r", "alpha": 0.5}

    def test_hgc_none_parameters_are_omitted(self):
        """Test that unset parameters do not reach matplotlib."""
        assert hgc(c=None, ec=None, bins=None).get_dict() == {}

    def test_hgc_extra_kwargs(self):
        """Test that keywords that are not histogram fields go to ``_extra``."""
        config = hgc(ls="--", rwidth=0.8, log=True)
        assert config._extra == {"ls": "--", "rwidth": 0.8, "log": True}

    def test_plot_hist_with_c_shorthand(self):
        """Test the case that used to raise ``Rectangle.set() got an unexpected keyword argument 'c'``."""
        ax = plot_hist(self.DATA, hist_config=hgc(bins=5, c="steelblue", ec="white", lw=2.0))
        patch = ax.patches[0]
        assert patch.get_facecolor()[:3] == matplotlib.colors.to_rgb("steelblue")
        assert patch.get_edgecolor()[:3] == matplotlib.colors.to_rgb("white")
        assert patch.get_linewidth() == 2.0

    def test_plot_hist_with_fc_shorthand(self):
        """Test that ``fc`` sets the face color."""
        ax = plot_hist(self.DATA, hist_config=hgc(bins=5, fc="tomato"))
        assert ax.patches[0].get_facecolor()[:3] == matplotlib.colors.to_rgb("tomato")

    def test_plot_hist_color_with_fc_override(self):
        """Test that ``color`` and ``fc`` are different parameters and may be given together, as in matplotlib."""
        config = hgc(bins=5, color="red", fc="blue")
        assert config.get_dict() == {"bins": 5, "color": "red", "facecolor": "blue"}
        plot_hist(self.DATA, hist_config=config)

    @pytest.mark.parametrize(
        "kwargs",
        [
            {"color": "r", "c": "b"},
            {"edgecolor": "k", "ec": "w"},
            {"facecolor": "b", "fc": "g"},
            {"linewidth": 1.0, "lw": 2.0},
        ],
    )
    def test_hgc_parameter_and_its_alias_conflict(self, kwargs):
        """Test that a parameter given together with its shorthand raises, as matplotlib does."""
        with pytest.raises(TypeError, match="aliases of one another") as exc_info:
            hgc(**kwargs)
        assert all(repr(name) in str(exc_info.value) for name in kwargs)

    def test_dict_hist_config_conflict_raises(self):
        """Test that a dict ``hist_config`` with a parameter and its shorthand raises instead of picking one."""
        with pytest.raises(TypeError, match="Got both 'edgecolor' and 'ec'"):
            plot_hist(self.DATA, hist_config={"edgecolor": "k", "ec": "w"})

    def test_dict_hist_config_shorthands(self):
        """Test that a dict ``hist_config`` resolves the same shorthands as the wrapper."""
        ax = plot_hist(self.DATA, hist_config={"bins": 5, "c": "steelblue", "fc": "navy", "ec": "white", "lw": 2.0})
        patch = ax.patches[0]
        assert patch.get_facecolor()[:3] == matplotlib.colors.to_rgb("navy")
        assert patch.get_edgecolor()[:3] == matplotlib.colors.to_rgb("white")

    def test_populate_conflict_applies_to_other_configs(self):
        """Test that the alias-conflict check is shared by every config's ``populate``."""
        with pytest.raises(TypeError, match="aliases of one another"):
            LinePlotConfig.populate({"color": "r", "c": "b"})
        with pytest.raises(TypeError, match="aliases of one another"):
            BarPlotConfig.populate({"color": "r", "fc": "b"})

    def test_populate_identity_aliases_do_not_conflict(self):
        """Test that keys that map to themselves (e.g. ``ecolor``, ``s``) are not reported as conflicts."""
        assert ErrorPlotConfig.populate({"ecolor": "r", "capsize": 3}).get_dict() == {"ecolor": "r", "capsize": 3}
        assert ScatterPlotConfig.populate({"s": 20, "c": "r"}).get_dict() == {"s": 20, "color": "r"}

    def test_histogram_config_alias(self):
        """Test that hgc references histogram_config."""
        assert hgc is histogram_config


WRAPPER_CASES = [
    pytest.param(lpc, LinePlotConfig, LINE_ATTRS, id="lpc"),
    pytest.param(epc, ErrorPlotConfig, ERROR_ATTRS, id="epc"),
    pytest.param(ebc, ErrorBandConfig, ERROR_BAND_ATTRS, id="ebc"),
    pytest.param(spc, ScatterPlotConfig, SCATTER_ATTRS, id="spc"),
    pytest.param(hgc, HistogramConfig, HIST_ATTRS, id="hgc"),
    pytest.param(bpc, BarPlotConfig, BAR_PLOT_ATTRS, id="bpc"),
]


def _named_parameters(wrapper):
    """Names of the explicit (non ``**kwargs``) parameters of a wrapper."""
    return [
        name
        for name, parameter in inspect.signature(wrapper).parameters.items()
        if parameter.kind is not inspect.Parameter.VAR_KEYWORD
    ]


@pytest.mark.parametrize(("wrapper", "config_cls", "mapping"), WRAPPER_CASES)
class TestWrapperPopulateConsistency:
    """Every wrapper must resolve its keys exactly like the ``populate`` of the config it builds."""

    def test_every_populate_shorthand_is_a_wrapper_parameter(self, wrapper, config_cls, mapping):
        """Test that no key ``populate`` understands is missing from the wrapper's signature."""
        assert set(mapping) <= set(_named_parameters(wrapper))

    def test_each_parameter_matches_populate(self, wrapper, config_cls, mapping):
        """Test that, for every parameter, the wrapper and ``populate`` build the same config."""
        for name in _named_parameters(wrapper):
            assert wrapper(**{name: 1}).get_dict() == config_cls.populate({name: 1}).get_dict(), name

    def test_all_parameters_together_match_populate(self, wrapper, config_cls, mapping):
        """Test that giving every parameter at once builds the same config as ``populate``."""
        names = _named_parameters(wrapper)
        # names of the same parameter are mutually exclusive, so keep only one of them
        names = list({mapping.get(name, name): name for name in names}.values())
        params = {name: i for i, name in enumerate(names, start=1)}
        from_wrapper = wrapper(**params, extra_kwarg="x")
        assert from_wrapper.get_dict() == config_cls.populate({**params, "extra_kwarg": "x"}).get_dict()

    def test_alias_with_full_name_raises(self, wrapper, config_cls, mapping):
        """Test that a shorthand given with the full name it stands for raises, whatever the entry point."""
        for alias, full_name in mapping.items():
            if alias == full_name:
                continue
            with pytest.raises(TypeError, match="aliases of one another"):
                wrapper(**{alias: 1, full_name: 2})
            with pytest.raises(TypeError, match="aliases of one another"):
                config_cls.populate({alias: 1, full_name: 2})

    def test_full_name_through_kwargs_lands_on_the_field(self, wrapper, config_cls, mapping):
        """Test that a full parameter name passed as an extra keyword is the field, not an ``_extra`` entry."""
        taken = set(_named_parameters(wrapper)) | config_cls().get_dict().keys()
        full_name = next(
            (name for name in config_cls.__dataclass_fields__ if name != "_extra" and name not in taken),
            None,
        )
        if full_name is None:
            pytest.skip("every field of this config is already a named parameter of the wrapper")
        config = wrapper(**{full_name: 7})
        assert getattr(config, full_name) == 7
        assert config._extra == {}

    def test_none_parameters_do_not_conflict(self, wrapper, config_cls, mapping):
        """Test that an unset shorthand next to its full name is not a conflict."""
        alias, full_name = next((a, f) for a, f in mapping.items() if a != f)
        config = wrapper(**{alias: None, full_name: 3})
        assert config.get_dict()[full_name] == 3


class TestErrorPlotConfigurationParity:
    """``epc`` gained ``mew`` so that it accepts everything ``ErrorPlotConfig.populate`` does."""

    def test_epc_mew(self):
        """Test that ``mew`` reaches the config under its full matplotlib name."""
        assert epc(mew=1.5).get_dict() == {"markeredgewidth": 1.5}

    def test_epc_positional_arguments_unchanged(self):
        """Test that adding ``mew`` did not move the existing positional parameters."""
        config = epc("r", 2.0, "--", 0.5, "k", 1.0, "o", 4.0, "b", "g", 6.0, 2.0, 3)
        assert config.get_dict() == {
            "color": "r",
            "linewidth": 2.0,
            "linestyle": "--",
            "alpha": 0.5,
            "ecolor": "k",
            "elinewidth": 1.0,
            "marker": "o",
            "markersize": 4.0,
            "markerfacecolor": "b",
            "markeredgecolor": "g",
            "capsize": 6.0,
            "capthick": 2.0,
            "errorevery": 3,
        }


class TestAliases:
    """Test that short aliases work correctly."""

    def test_lpc_alias(self):
        """Test that lpc is an alias for line_plot_configuration."""
        config = lpc(c="red", lw=2.0)
        assert isinstance(config, LinePlotConfig)
        assert config.color == "red"
        assert config.linewidth == 2.0

    def test_epc_alias(self):
        """Test that epc is an alias for error_plot_configuration."""
        config = epc(c="blue", ecolor="red")
        assert isinstance(config, ErrorPlotConfig)
        assert config.color == "blue"
        assert config.ecolor == "red"

    def test_ebc_alias(self):
        """Test that ebc is an alias for error_band_configuration."""
        config = ebc(c="green", alpha=0.5)
        assert isinstance(config, ErrorBandConfig)
        assert config.color == "green"
        assert config.alpha == 0.5

    def test_spc_alias(self):
        """Test that spc is an alias for scatter_plot_configuration."""
        config = spc(c="yellow", s=75.0)
        assert isinstance(config, ScatterPlotConfig)
        assert config.color == "yellow"
        assert config.s == 75.0

    def test_aliases_are_same_functions(self):
        """Test that aliases reference the same function objects."""
        assert lpc is line_plot_configuration
        assert epc is error_plot_configuration
        assert ebc is error_band_configuration
        assert spc is scatter_plot_configuration
        assert bpc is bar_plot_configuration


class TestConfigIntegration:
    """Test that configs work together in realistic scenarios."""

    def test_multiple_configs_creation(self):
        """Test creating multiple config objects."""
        line_cfg = lpc(c="blue", lw=2.0)
        error_cfg = epc(ecolor="red", capsize=5.0)
        band_cfg = ebc(c="lightblue", alpha=0.3)
        scatter_cfg = spc(c="green", s=50)

        assert isinstance(line_cfg, LinePlotConfig)
        assert isinstance(error_cfg, ErrorPlotConfig)
        assert isinstance(band_cfg, ErrorBandConfig)
        assert isinstance(scatter_cfg, ScatterPlotConfig)

    def test_configs_are_independent(self):
        """Test that config objects are independent."""
        config1 = lpc(c="red")
        config2 = lpc(c="blue")

        assert config1.color == "red"
        assert config2.color == "blue"
        assert config1 is not config2

    def test_config_with_multiple_extra_params(self):
        """Test configs with many extra parameters."""
        config = lpc(c="red", lw=2.0, zorder=5, rasterized=True, clip_on=False, custom_attr="test")
        assert isinstance(config, LinePlotConfig)
        assert config.color == "red"
        assert config.linewidth == 2.0
        assert config._extra == {"zorder": 5, "rasterized": True, "clip_on": False, "custom_attr": "test"}


class TestEdgeCases:
    """Test edge cases and special scenarios."""

    def test_all_none_parameters(self):
        """Test that None parameters are handled correctly."""
        line_cfg = lpc(c=None, lw=None, ls=None)
        assert isinstance(line_cfg, LinePlotConfig)
        assert line_cfg.color is None
        assert line_cfg.linewidth is None
        assert line_cfg.linestyle is None

    def test_zero_values(self):
        """Test with zero values (valid but edge case)."""
        line_cfg = lpc(lw=0, alpha=0)
        assert line_cfg.linewidth == 0
        assert line_cfg.alpha == 0

    def test_empty_kwargs(self):
        """Test configs with empty extra kwargs."""
        config = lpc(c="red")
        assert config._extra == {}

    def test_mixed_types_in_sequences(self):
        """Test sequences with mixed compatible types."""
        # This should work as Python allows it
        config = lpc(lw=[1, 2.5, 3])
        assert config.linewidth == [1, 2.5, 3]

    def test_single_element_sequence(self):
        """Test sequences with single elements."""
        config = lpc(c=["red"])
        assert config.color == ["red"]
