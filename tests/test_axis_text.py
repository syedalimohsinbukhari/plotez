"""Tests for how axis labels and titles are filled in, kept and overridden."""

import matplotlib.pyplot as plt
import numpy as np
import pytest

from plotez import (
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

X = np.arange(1.0, 6.0)
Y = X**2


def _dual(x_label=None, y_label=None, **kwargs):
    return plot_with_dual_axes(X, Y, axis_labels=(x_label, y_label, None), **kwargs)


def _xyy(x_label=None, y_label=None, **kwargs):
    return plot_xyy(X, Y, -Y, x_label=x_label, y1_label=y_label, **kwargs)


def _xxy(x_label=None, y_label=None, **kwargs):
    return plot_xxy(X, -X, Y, x1_label=x_label, y_label=y_label, **kwargs)


def _barh(x_label=None, y_label=None, **kwargs):
    # swapped, so that `x_label` below always means the text on the x-axis
    return plot_barh(X, Y, x_label=y_label, y_label=x_label, **kwargs)


# name -> (call, x-axis default, y-axis default)
CASES = {
    "plot_xy": (lambda **k: plot_xy(X, Y, **k), "X", "Y"),
    "plot_xyy": (_xyy, "X", r"Y$_1$"),
    "plot_xxy": (_xxy, r"X$_1$", "Y"),
    "plot_with_dual_axes": (_dual, "X", r"Y$_1$"),
    "plot_errorband": (lambda **k: plot_errorband(X, Y, y_lower=Y - 1, y_upper=Y + 1, **k), "X", "Y"),
    "plot_errorband_relative": (lambda **k: plot_errorband_relative(X, Y, y_lower=1, **k), "X", "Y"),
    "plot_errorbar": (lambda **k: plot_errorbar(X, Y, y_err=1, **k), "X", "Y"),
    "plot_hist": (lambda **k: plot_hist(Y, **k), "X", "Counts"),
    "plot_hist_density": (lambda **k: plot_hist(Y, hist_config={"density": True}, **k), "X", "Density"),
    "plot_density": (lambda **k: plot_density(Y, **k), "X", "Density"),
    "plot_bar": (lambda **k: plot_bar(X, Y, **k), "X", "Y"),
    "plot_barh": (_barh, "Y", "X"),
}

all_functions = pytest.mark.parametrize(("call", "x_default", "y_default"), CASES.values(), ids=CASES.keys())


def _primary(result):
    return result[0] if isinstance(result, tuple) else result


def _text(axis):
    return axis.get_xlabel(), axis.get_ylabel(), axis.get_title()


@pytest.fixture
def labelled_axis():
    """Provide an axis whose text also has a non-default style."""
    _, axis = plt.subplots()
    axis.set_xlabel("Time", loc="right")
    axis.set_ylabel("Signal", fontsize=21)
    axis.set_title("Run 12", fontsize=30)
    return axis


@all_functions
def test_defaults_without_axis(call, x_default, y_default):
    """A new figure gets the default axis labels and no title."""
    assert _text(_primary(call())) == (x_default, y_default, "")


@all_functions
def test_defaults_on_unlabelled_axis(call, x_default, y_default):
    """An unlabelled `axis` gets the same text as a new figure."""
    _, axis = plt.subplots()
    call(axis=axis)
    assert _text(axis) == (x_default, y_default, "")


@all_functions
def test_existing_text_is_kept(call, x_default, y_default, labelled_axis):
    """Omitted labels leave the text on `axis` alone, style included."""
    call(axis=labelled_axis)
    assert _text(labelled_axis) == ("Time", "Signal", "Run 12")
    assert labelled_axis.xaxis.label.get_ha() == "right"
    assert labelled_axis.yaxis.label.get_fontsize() == 21
    assert labelled_axis.title.get_fontsize() == 30


@all_functions
def test_missing_label_is_filled(call, x_default, y_default):
    """Each label is decided on its own: one is kept, the empty one gets its default."""
    _, axis = plt.subplots()
    axis.set_xlabel("Time")
    call(axis=axis)
    assert _text(axis) == ("Time", y_default, "")


@all_functions
def test_explicit_text_wins(call, x_default, y_default, labelled_axis):
    """Explicit text replaces existing text, even when it equals a default."""
    call(axis=labelled_axis, x_label="X", y_label="Y", plot_title="New")
    assert _text(labelled_axis) == ("X", "Y", "New")


@all_functions
def test_empty_string_blanks(call, x_default, y_default, labelled_axis):
    """An empty string blanks existing text."""
    call(axis=labelled_axis, x_label="", y_label="", plot_title="")
    assert _text(labelled_axis) == ("", "", "")


def test_two_column_file(temp_csv_file, labelled_axis):
    """The file reader follows the same rule."""
    assert _text(plot_two_column_file(temp_csv_file)) == ("X", "Y", "")
    plot_two_column_file(temp_csv_file, axis=labelled_axis)
    assert _text(labelled_axis) == ("Time", "Signal", "Run 12")


def test_secondary_axis_labels(labelled_axis):
    """The secondary axis gets its default or the explicit label, whatever the primary axis carries."""
    assert plot_xyy(X, Y, -Y, axis=labelled_axis)[1].get_ylabel() == r"Y$_2$"
    assert plot_xxy(X, -X, Y)[1].get_xlabel() == r"X$_2$"
    assert plot_xyy(X, Y, -Y, y2_label="")[1].get_ylabel() == ""
    assert plot_xxy(X, -X, Y, x2_label="Alt")[1].get_xlabel() == "Alt"


def test_barh_swaps_labels(labelled_axis):
    """`plot_barh` puts `x_label` on the vertical category axis and keeps the other label."""
    plot_barh(X, Y, x_label="Category", axis=labelled_axis)
    assert _text(labelled_axis) == ("Time", "Category", "Run 12")


def test_two_subplots_has_no_default_title():
    """`two_subplots` adds a figure title only when asked."""
    axes = two_subplots([X, X], [Y, Y])
    assert axes.flat[0].figure.get_suptitle() == ""
    axes = two_subplots([X, X], [Y, Y], plot_title="Both")
    assert axes.flat[0].figure.get_suptitle() == "Both"
