Configuration and Validation
============================

Config objects make styles reusable, while domain-specific exceptions and early validation make invalid inputs predictable.
Complete class signatures, fields, and shorthand tables are available in :doc:`../api`.

.. contents:: Sections
   :local:
   :depth: 1

----

Config Classes
--------------

``LinePlotConfig`` and its siblings ``ErrorPlotConfig``, ``ErrorBandConfig``, ``ScatterPlotConfig``, ``HistogramConfig``, and ``BarPlotConfig`` provide IDE autocomplete and can be reused across plots.
Any matplotlib parameter not covered by a named field can be forwarded through the ``_extra`` dictionary.

Every ``*_config`` / ``plot_config`` keyword also accepts a plain ``dict`` in place of the config object — useful for one-off styling without an import:

.. code-block:: python

   from plotez import plot_xy

   plot_xy(x, y, plot_config={"color": "steelblue", "linewidth": 2, "linestyle": "--"})

In every case the dict is run through the matching config class's ``populate()``, so shorthand aliases (see :ref:`shorthand-key-reference`) resolve normally and anything that is not a known field is forwarded to matplotlib.
For ``plot_config`` on ``plot_xy`` and its dual-axis/grid relatives the class is ``ScatterPlotConfig`` when ``is_scatter=True`` and ``LinePlotConfig`` otherwise, so ``{"c": "steelblue", "lw": 2}`` and ``lpc(c="steelblue", lw=2)`` draw the same line.

Passing something that is neither the expected config class, a ``dict`` nor ``None`` (a ``LinePlotConfig`` as ``bar_config``, say) raises a ``ConfigurationError`` that names the argument, instead of being ignored.

.. literalinclude:: ../../examples/rtd_images/RTD_E5-2_errorbar_customized.py
   :language: python
   :lines: 3-32

.. image:: ../../examples/rtd_images/RTD_E5-2_errorbar_customized.png

----

Shorthand Helpers
-----------------

``lpc``, ``epc``, ``ebc``, ``spc``, ``hgc``, and ``bpc`` are factory functions that accept familiar matplotlib aliases such as ``c``, ``lw``, ``ls``, ``ms``, ``mec``, and ``mfc`` and return the corresponding config object.

.. code-block:: python

   from plotez import lpc, epc, ebc, spc, hgc, bpc

   line = lpc(c='steelblue', lw=2, ls='--', marker='o', ms=4)
   ep = epc(c='darkblue', ls=':', lw=2, marker='d', ms=6, capsize=8, elinewidth=2, ecolor='red')
   band = ebc(c='cyan', alpha=0.3, ec='k', ls='--', hatch='/')
   dots = spc(c='orange', s=40, alpha=0.7, marker='^')
   hist = hgc(bins=40, c='steelblue', ec='white', alpha=0.8)
   bars = bpc(fc='steelblue', ec='black', lw=1.5, alpha=0.8)

The wrappers, the ``populate()`` methods, and plain ``dict`` configs all resolve aliases the same way.
Giving a parameter together with its alias (``c`` and ``color``, say) raises a ``TypeError``, as it does in matplotlib, instead of silently picking one.

See the :ref:`shorthand-key-reference` for every supported alias.

----

Exception Hierarchy
-------------------

PlotEZ provides domain-specific exceptions for clear, catchable error handling.
All public exceptions are available from ``plotez.errors``.

.. code-block:: text

   PlotEZError
   +-- OrientationError
   +-- DataError
   |   +-- ShapeError
   |   +-- DataLengthError
   |   +-- EmptyDataError
   |   +-- ColumnCountError
   +-- ConfigurationError
       +-- AxisLabelError
       +-- TwinXDataError
       +-- TwinYDataError
       +-- XArrayNot1D
       +-- YArrayNot1D

Catch a specific exception when recovery depends on the failure:

.. code-block:: python

   import numpy as np
   from plotez import plot_errorbar
   from plotez.errors import ShapeError

   x = np.array([1, 2, 3])
   y = np.array([1, 2, 3])
   bad_err = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

   try:
       plot_errorbar(x, y, x_err=bad_err)
   except ShapeError as error:
       print(f"Invalid error array: {error}")

Use ``DataError`` or ``ConfigurationError`` when one handler can cover a related group of failures.
The :doc:`../api` reference documents each exception.

----

Shape and Length Validation
---------------------------

Public plotting functions validate inputs before calling matplotlib.
Data arrays that represent a single series must be one-dimensional, arrays that align must have equal lengths, and asymmetric error arrays must have shape ``(2, N)``.

``ShapeError`` reports invalid dimensionality or error-array shape.
``DataLengthError`` separately reports arrays that do not align:

.. code-block:: python

   from plotez import plot_xy
   from plotez.errors import DataLengthError

   try:
       plot_xy([1, 2, 3], [10, 20])
   except DataLengthError as error:
       print(f"Data does not align: {error}")

Grid functions also validate that the provided data fits the requested grid, and file plotting validates row and column counts before plotting.

----

Labels on an Existing Axis
--------------------------

PlotEZ fills in what is missing, but never replaces what is there.
When you draw on your own ``axis``:

* a label or title you leave out (or pass as ``None``) keeps the text already on the axis, including its font size and position.
  An axis label that is still empty gets the default; an empty title stays empty.
* a string always wins, and ``""`` blanks the label or title.

.. code-block:: python

   import matplotlib.pyplot as plt
   from plotez import plot_errorband, plot_xy

   fig, ax = plt.subplots()
   plot_xy(x, y, x_label="Time (s)", y_label="Signal", plot_title="Run 12", axis=ax)
   plot_errorband(x, y, y_lower=y - 0.1, y_upper=y + 0.1, axis=ax)  # keeps all three

An empty label cannot be told apart from one blanked on purpose, so pass ``""`` again on each call that should leave it blank.
``n_plotter`` and ``two_subplots`` create their own figure, so there is nothing to keep.

----

Label Collections
-----------------

Label parameters such as ``data_labels``, ``x_labels``, ``y_labels``, ``subplot_titles``, and ``axis_labels`` accept either a ``list[str]`` or ``tuple[str, ...]``.
Both forms behave the same, and your collection is never modified.

``axis_labels`` on ``plot_with_dual_axes`` also accepts ``None`` for individual entries, for example ``axis_labels=("Time (s)", None, None)``.
Those labels follow the rule in the section above.

.. code-block:: python

   from plotez import two_subplots

   axs = two_subplots(
       x_list,
       y_list,
       x_labels=["Time (s)", "Time (s)"],
       y_labels=("Amplitude", "Phase"),
   )
