<!-- [[[cog
from pathlib import Path

import black
import cog

WIDTH = 80  # what fits in the code boxes on GitHub and PyPI without scrolling


def show(name):
    """Insert an example script, without its docstring and the code that only saves the image."""
    code = Path(f"examples/ex_images/{name}.py").read_text().split('"""', 2)[2].split("# plt.show()")[0]
    code = code.replace("SAVE_DPI, ", "")
    if "plt." not in code:
        code = code.replace("import matplotlib.pyplot as plt\n", "").replace("from matplotlib import pyplot as plt\n", "")
    assert "SAVE_DPI" not in code, f"{name}: import SAVE_DPI before another name"
    code = black.format_str(code.strip(), mode=black.Mode(line_length=WIDTH))
    too_long = [line for line in code.splitlines() if len(line) > WIDTH]
    assert not too_long, f"{name}: shorten these lines to {WIDTH} characters: {too_long}"
    cog.outl("```python\n" + code + "```")
]]] -->
<!-- [[[end]]] -->

![BANNER](plotez_readme_banner.svg)

# plotEZ

**Mundane plotting made easy.**

![GitHub Release](https://img.shields.io/github/v/release/syedalimohsinbukhari/plotez?color=magenta)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/plotez?)
![GitHub-licence](https://img.shields.io/github/license/syedalimohsinbukhari/plotez?color=darkblue)
![GiHub-CodeCoverage](https://img.shields.io/codecov/c/github/syedalimohsinbukhari/plotez?color=cyan)
![GitHub top language](https://img.shields.io/github/languages/top/syedalimohsinbukhari/plotez?color=lightgreen)
![GitHub contributors](https://img.shields.io/github/contributors/syedalimohsinbukhari/plotez?color=gold)
![Github Issues](https://img.shields.io/github/issues/syedalimohsinbukhari/plotez?color=orange)
![GitHub OPEN PRs](https://img.shields.io/github/issues-pr/syedalimohsinbukhari/plotez?color=darkred)
![GitHub CLOSED PRs](https://img.shields.io/github/issues-pr-closed/syedalimohsinbukhari/plotez?color=darkgreen)

`plotez` is a Python library that simplifies common matplotlib plotting tasks with an intuitive API. Create complex
plots
with minimal boilerplate code.

## Project Status

| Item           | Status                                                                                  |
|----------------|-----------------------------------------------------------------------------------------|
| Latest version | v0.4.0                                                                                  |
| Python support | 3.10 · 3.11 · 3.12                                                                      |
| Test coverage  | 85%+                                                                                    |
| Type hints     | PEP 561 compliant (`py.typed`)                                                          |
| Documentation  | [Read the Docs](https://plotez.readthedocs.io)                                          |
| Changelog      | [CHANGELOG](https://github.com/syedalimohsinbukhari/plotez/blob/master/docs/CHANGELOG.md) |
| License        | MIT                                                                                     |

## Features

- **Simple API**: Create complex plots with just a few lines of code
- **Error Bar Plotting**: Comprehensive error bar support with enhanced styling options
- **Error Band Plotting**: Shaded error band support via `plot_errorband`, `plot_errorband_relative`, and
  `ErrorBandConfig`
- **Histogram & Density Plotting**: `plot_hist` and `plot_density` with `HistogramConfig` / `hgc`
- **Bar & Horizontal Bar Plotting**: `plot_bar` and `plot_barh` with `BarPlotConfig`, including per-bar styling via
  list-valued parameters
- **Dual-Axis Support**: Easy creation of dual y-axis or dual x-axis plots
- **Multi-Panel Layouts**: Flexible subplot arrangements with automatic labeling
- **File Integration**: Direct plotting from CSV files
- **Plays Well With Your Axes**: Draw on an existing `axis` and the labels and title already there are kept
- **Extensive Customization**: Full control over plot appearance via parameter classes, or a plain `dict` with matplotlib-style shorthand keys
- **Opt-In Styling**: Publication-ready style convention is off by default (importing plotez never mutates your project's matplotlib rcParams); opt in via `plotez.enable_style()` at runtime or the `PLOTEZ_AUTO_STYLE` environment variable at import time
- **Custom Exceptions**: Domain-specific exceptions for clear, catchable error handling
- **Early Input Validation**: Clear `ShapeError`, `DataLengthError`, and `EmptyDataError` failures before matplotlib
- **Type Safety**: Complete type hints for better IDE support and type checking (PEP 561 compliant)
- **Well Tested**: Comprehensive test suite with 85%+ coverage

## Installation

### From PyPI

```bash
pip install plotez
```

### From Source

```bash
git clone https://github.com/syedalimohsinbukhari/plotez.git
cd plotez
pip install -e .
```

### Development Installation

```bash
pip install -e . --group dev   # pip >= 25.1
# or
uv sync --group dev
```

## Quick Start

<!-- [[[cog show("README_E1_simple") ]]] -->
```python
import numpy as np

from plotez import plot_xy

x = np.linspace(0, 10, 100)
y = np.sin(x)
plot_xy(x, y, data_label="X vs Y")
```
<!-- [[[end]]] -->

![README_E1_simple](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E1_simple.png)

That's it. Three lines for a labeled plot.

## Examples

### Scientific Error Bars

<!-- [[[cog show("README_E2_scientific_errorbars") ]]] -->
```python
import numpy as np

from plotez import ErrorPlotConfig, plot_errorbar

rng = np.random.default_rng(1234)

x = np.linspace(0, 10, 20)
y = np.sin(x)
y_err = 0.2 * rng.random(size=y.shape)

ep = ErrorPlotConfig(
    color="darkblue",
    marker="o",
    capsize=5,
    ecolor="red",
    markerfacecolor="lime",
)
plot_errorbar(
    x, y, y_err=y_err, data_label="X vs Y\n(with errors)", errorbar_config=ep
)
```
<!-- [[[end]]] -->

![README_E2_scientific_errorbars](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E2_scientific_errorbars.png)

Professional error bars in a few lines of config. `ecolor` sets the error bar colour independently from the line colour.

---

### Dual Y-Axis

<!-- [[[cog show("README_E3_dual_y_axis") ]]] -->
```python
import numpy as np

from plotez import plot_xyy

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.exp(-x / 10)

plot_xyy(
    x,
    y1,
    y2,
    x_label="Time (s)",
    y1_label="Signal (V)",
    y2_label="Decay",
    data_labels=("Oscillation", "Envelope"),
)
```
<!-- [[[end]]] -->

![README_E3_dual_y_axis](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E3_dual_y_axis.png)

Dual axes done right. No `ax.twinx()` gymnastics.

---

### Multi-Panel Grid

<!-- [[[cog show("README_E4_multi_panel_grid") ]]] -->
```python
import numpy as np

from plotez import n_plotter

x_data = [np.linspace(0, 10, 100) for _ in range(4)]
y_data = [
    np.sin(x_data[0]),
    np.cos(x_data[1]),
    np.tan(x_data[2] / 5),
    x_data[3] ** 2 / 100,
]

n_plotter(
    x_data,
    y_data,
    n_rows=2,
    n_cols=2,
    data_labels=["X1 vs Y1", "X2 vs Y2", "X3 vs Y3", "X4 vs Y4"],
)
```
<!-- [[[end]]] -->

![README_E4_multi_panel_grid](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E4_multi_panel_grid.png)

Four plots, one function call.

---

### Error Bands

Use `ErrorBandConfig` and `LinePlotConfig` for explicit, IDE-friendly configuration:

<!-- [[[cog show("README_E5-1_error_band") ]]] -->
```python
import numpy as np

from plotez import ErrorBandConfig, LinePlotConfig, plot_errorband

x = np.linspace(0, 10, 50)
y = np.sin(x)
y_lower = y - 0.2
y_upper = y + 0.2

# Use ErrorBandConfig to customize the error band
band_config = ErrorBandConfig(color="darkblue", alpha=0.25)

# Use LinePlotConfig to customize the central line
plot_config = LinePlotConfig(
    color="gold",
    linewidth=2,
    linestyle="--",
    marker="o",
    markersize=5,
    markeredgecolor="k",
)

# Pass the configurations to the `plot_errorband` function
plot_errorband(
    x,
    y,
    y_lower,
    y_upper,
    data_label="Measurement",
    band_config=band_config,
    line_config=plot_config,
)
```
<!-- [[[end]]] -->

![README_E5-1_error_band](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E5-1_error_band.png)

The same result using the `ebc` / `lpc` shorthand aliases — familiar matplotlib parameter names, no class imports
needed:

<!-- [[[cog show("README_E5-2_error_band") ]]] -->
```python
import numpy as np

from plotez import ebc, lpc, plot_errorband

x = np.linspace(0, 10, 50)
y = np.sin(x)
y_lower = y - 0.2
y_upper = y + 0.2

# `ebc` as a proxy to `ErrorBandConfig`: it uses conventional matplotlib
# parameter names
band_config = ebc(c="darkblue", alpha=0.25)

# `lpc` as a proxy to `LinePlotConfig`: it uses conventional matplotlib
# parameter names
plot_config = lpc(c="gold", lw=2, ls="--", marker="o", ms=5, mec="k")

# Pass the configurations to the `plot_errorband` function
plot_errorband(
    x,
    y,
    y_lower,
    y_upper,
    data_label="Measurement",
    band_config=band_config,
    line_config=plot_config,
)
```
<!-- [[[end]]] -->

![README_E5-2_error_band](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E5-2_error_band.png)

---

### Full Customization

<!-- [[[cog show("README_E6_full_customization") ]]] -->
```python
import numpy as np

from plotez import LinePlotConfig, plot_xyy

x = np.linspace(0, 10, 50)
y1, y2 = np.sin(x), np.cos(x)

# The `LinePlotConfig` class can also handle non-defined keywords using the
# `_extra` parameter
config = LinePlotConfig(
    linestyle=["--", "-."],
    color=["crimson", "gold"],
    marker=["o", "s"],
    markersize=[8, 8],
    markeredgecolor=["black", "black"],
    _extra={"markevery": [5, 5]},
)

plot_xyy(x, y1, y2, plot_config=config)
```
<!-- [[[end]]] -->

![README_E6_full_customization](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E6_full_customization.png)

Config classes for when defaults aren't enough. Use `_extra` to pass any matplotlib parameter not covered by the
dataclass fields.

---

### Histogram / Density

Use `plot_hist` with the `hgc` shorthand to configure and plot a histogram in one go.
Switch to `plot_density` to get normalised probability density instead of raw counts — everything else stays the same.
Both functions accept one 1D dataset per call.

<!-- [[[cog show("README_E7_histogram") ]]] -->
```python
import numpy as np

from plotez import hgc, plot_hist

rng = np.random.default_rng(42)
data = rng.normal(loc=0, scale=1, size=5000)

h_cfg = hgc(bins=40, color="steelblue", ec="white", alpha=0.8)

plot_hist(
    data,
    x_label="Value",
    plot_title="Histogram of Normal Distribution",
    data_label="Normal",
    hist_config=h_cfg,
)
```
<!-- [[[end]]] -->

![README_E7_histogram](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E7_histogram.png)

Swap `plot_hist` for `plot_density` to get the probability density on the y-axis.

---

### Bar Plots

`plot_bar` and `plot_barh` share a `BarPlotConfig`; pass a `list` for `color`, `edgecolor`, `linewidth`, `alpha`,
`width`, or `hatch` to style each bar individually.

<!-- [[[cog show("README_E9_bar_plot") ]]] -->
```python
import numpy as np

from plotez import BarPlotConfig, plot_bar

categories = ["A", "B", "C", "D", "E"]
values = np.array([23, 45, 12, 39, 28])

b_cfg = BarPlotConfig(color="steelblue", edgecolor="black", alpha=0.85)
plot_bar(
    categories,
    values,
    x_label="Category",
    y_label="Value",
    plot_title="Bar Plot",
    bar_config=b_cfg,
)
```
<!-- [[[end]]] -->

![README_E9_bar_plot](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E9_bar_plot.png)

Swap `plot_bar` for `plot_barh` to flip to horizontal bars — `x_data` stays the categories, `y_data` stays the bar
lengths.

### Opt-In Styling

plotez never changes your project's global matplotlib style just because you imported it. Call
`plotez.enable_style()` to apply its publication-ready convention (serif fonts, grid, tick geometry) at
runtime, and `plotez.disable_style()` to revert to matplotlib's own defaults — or set
`PLOTEZ_AUTO_STYLE=1` in the environment before `import plotez` to apply it automatically.

<!-- [[[cog show("README_E8_style_comparison") ]]] -->
```python
import matplotlib.pyplot as plt
import numpy as np

import plotez
from plotez import plot_errorbar

rng = np.random.default_rng(7)
x = np.linspace(0, 10, 20)
y = np.sin(x)
y_err = 0.2 * rng.random(size=y.shape)

fig = plt.figure(figsize=(15, 4.5))

# plotez does not auto-apply its style on import by default. Set
# PLOTEZ_AUTO_STYLE=1 (or "true"/"yes") before `import plotez` to opt in
# globally instead of calling enable_style() at runtime, as shown below.
# Each axes below is created right after its style call -- matplotlib snapshots
# rcParams like `axes.grid`/`font.family` onto an Axes at creation time, so
# creating every panel upfront would make them all look identical regardless.
ax1 = fig.add_subplot(1, 3, 1)
plot_errorbar(
    x,
    y,
    y_err=y_err,
    plot_title="Default (no plotez style)",
    data_label="sin(x)",
    axis=ax1,
)

plotez.enable_style()
ax2 = fig.add_subplot(1, 3, 2)
plot_errorbar(
    x,
    y,
    y_err=y_err,
    plot_title="After enable_style()",
    data_label="sin(x)",
    axis=ax2,
)

plotez.disable_style()
ax3 = fig.add_subplot(1, 3, 3)
plot_errorbar(
    x,
    y,
    y_err=y_err,
    plot_title="After disable_style()",
    data_label="sin(x)",
    axis=ax3,
)

for ax in (ax1, ax2, ax3):
    ax.legend(loc="best")

plt.tight_layout()
```
<!-- [[[end]]] -->

![README_E8_style_comparison](https://raw.githubusercontent.com/syedalimohsinbukhari/plotez/refs/heads/master/examples/ex_images/README_E8_style_comparison.png)

Set `PLOTEZ_AUTO_STYLE=1` before `import plotez` to skip the explicit `enable_style()` call and apply the
convention globally for the process.

## Development

### Running Tests

```bash
pytest
```

### With Coverage Report

```bash
pytest --cov=src/plotez --cov-report=html
```

### Type Checking

```bash
mypy src/plotez
```

### Updating the README Examples

The Python code in this README is copied from the scripts in `examples/ex_images`. Edit the script, not the README, then
run the command below. It also wraps the code to 80 characters.

```bash
uvx --from cogapp --with black==26.12.0 cog -r README.md
```

### Building Documentation

```bash
cd docs
make html
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License – see [LICENSE](LICENSE) file for details.

## Authors

- Syed Ali Mohsin Bukhari - [ali.mohsin@ist.edu.pk](mailto:ali.mohsin@ist.edu.pk)

## Links

- **Repository**: https://github.com/syedalimohsinbukhari/plotez
- **Issues**: https://github.com/syedalimohsinbukhari/plotez/issues
