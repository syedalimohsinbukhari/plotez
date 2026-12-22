Data Workflows
==============

PlotEZ includes helpers for distributions, delimited files, and integration with figures created directly through matplotlib.
Complete signatures and parameter details are available in :doc:`../api`.

.. contents:: Sections
   :local:
   :depth: 1

----

Histograms
----------

``plot_hist`` wraps ``ax.hist`` with the same config-object pattern used throughout PlotEZ. ``hgc``
(short for ``histogram_config``) is the companion factory function: pass familiar histogram parameters as keyword
arguments and get a ``HistogramConfig`` back.
``x_data`` must be one-dimensional; call ``plot_hist`` once per dataset when plotting multiple distributions.
Without a ``bins`` setting, 32 bins are used.

.. literalinclude:: ../../examples/rtd_images/RTD_E13_histogram.py
   :language: python
   :lines: 3-20

.. image:: ../../examples/rtd_images/RTD_E13_histogram.png

----

Density Plots
-------------

``plot_density`` is a thin wrapper around ``plot_hist`` that automatically sets ``density=True`` so the y-axis shows
probability density instead of raw counts.
Pass a ``HistogramConfig`` (or ``hgc``) as usual; ``density`` is enforced regardless of the config value. Your config
object is not modified, so you can reuse it with ``plot_hist``.
The y-axis is labelled ``Density`` unless you pass ``y_label`` or the axis already has a label.
The same 1D input requirement applies.

.. literalinclude:: ../../examples/rtd_images/RTD_E14_density.py
   :language: python
   :lines: 3-20

.. image:: ../../examples/rtd_images/RTD_E14_density.png

----

Bar Plots
---------

``plot_bar`` and ``plot_barh`` take the same arguments: ``x_data`` supplies the categories and ``y_data`` the bar
lengths either way. ``plot_barh`` only swaps the axes, so ``x_label`` still names the categories and ``width`` still sets
the bar thickness.

Style the bars with ``BarPlotConfig``, its shorthand ``bpc``, or a plain ``dict``. Pass a ``list`` for ``color``,
``edgecolor``, ``linewidth``, ``alpha``, ``width``, or ``hatch`` to style each bar individually; a scalar applies to
every bar. A list whose length differs from the number of bars raises a ``UserWarning``, and its values are cycled.

.. literalinclude:: ../../examples/rtd_images/RTD_E17_bar_plot.py
   :language: python
   :lines: 3-26

.. image:: ../../examples/rtd_images/RTD_E17_bar_plot.png

One color per bar, using the shorthand:

.. code-block:: python

   from plotez import bpc, plot_bar

   plot_bar(["A", "B", "C"], [23, 45, 12], bar_config=bpc(c=["steelblue", "tomato", "gold"], ec="black"))

----

Plotting Two-Column Files
-------------------------

``plot_two_column_file`` reads any two-column delimited file directly.
The file must contain at least two data rows and exactly two columns (x, y); use ``skip_header=True`` to ignore a header row.
Empty and single-row files raise ``EmptyDataError``.

.. literalinclude:: ../../examples/rtd_images/RTD_E11_from_files.py
   :language: python
   :lines: 3-16

.. image:: ../../examples/rtd_images/RTD_E11_from_files.png

----

Existing Matplotlib Axes
------------------------

Every ``plotez`` function except the grid functions accepts an ``axis`` keyword, so it can draw into an existing
matplotlib figure. Labels and titles already on that axis are kept unless you pass new ones; see
:doc:`configuration_validation` for the exact rule.

Return types are axes-only:

* Single-axis functions return ``Axes``.
* Dual-axis functions (``plot_xyy`` and ``plot_xxy``) return ``tuple[Axes, Axes]``.
* ``plot_with_dual_axes`` returns ``tuple[Axes, Axes]``, or a single ``Axes`` when no secondary axis is requested.
* Grid functions (``n_plotter`` and ``two_subplots``) return a shaped
  ``(n_rows, n_cols)`` ``ndarray`` of ``Axes``.

The parent ``Figure`` is always accessible through ``ax.get_figure()``.

.. literalinclude:: ../../examples/rtd_images/RTD_E12_matplotlib_integration.py
   :language: python
   :lines: 3-19

.. image:: ../../examples/rtd_images/RTD_E12_matplotlib_integration.png
