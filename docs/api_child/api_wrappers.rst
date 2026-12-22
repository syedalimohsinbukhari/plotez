Wrappers and Shorthand Keys
===========================

These factory functions provide a concise, keyword-driven way to build config objects without importing the dataclass
names directly. All are available from the top-level ``plotez`` namespace.

Wrapper Functions
-----------------

Each function has a short alias that can be used interchangeably:

+-------------------------------+-------------+
| Long-form function            | Short alias |
+===============================+=============+
| ``line_plot_configuration``   | ``lpc``     |
+-------------------------------+-------------+
| ``error_plot_configuration``  | ``epc``     |
+-------------------------------+-------------+
| ``error_band_configuration``  | ``ebc``     |
+-------------------------------+-------------+
| ``scatter_plot_configuration``| ``spc``     |
+-------------------------------+-------------+
| ``histogram_config``          | ``hgc``     |
+-------------------------------+-------------+
| ``bar_plot_configuration``    | ``bpc``     |
+-------------------------------+-------------+

.. autofunction:: plotez.line_plot_configuration

.. autofunction:: plotez.error_plot_configuration

.. autofunction:: plotez.error_band_configuration

.. autofunction:: plotez.scatter_plot_configuration

.. autofunction:: plotez.histogram_config

.. autofunction:: plotez.bar_plot_configuration

.. _shorthand-key-reference:

Shorthand Key Reference
-----------------------

All ``populate()`` class methods (and so a plain ``dict`` passed as a ``*_config`` argument) and the wrapper functions
accept shorthand aliases in place of full matplotlib parameter names. Each wrapper builds its config through the
matching ``populate()``, so a wrapper call and the equivalent ``dict`` always give the same result, and every key in
the tables below is accepted by both. Giving a parameter together with its alias (``c`` and ``color``, say) raises a
``TypeError``, as it does in matplotlib.

Line and Error-Bar Parameters
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

+----------+---------------------+
| Alias    | Full parameter name |
+==========+=====================+
| ``ls``   | ``linestyle``       |
+----------+---------------------+
| ``lw``   | ``linewidth``       |
+----------+---------------------+
| ``c``    | ``color``           |
+----------+---------------------+
| ``ms``   | ``markersize``      |
+----------+---------------------+
| ``mec``  | ``markeredgecolor`` |
+----------+---------------------+
| ``mfc``  | ``markerfacecolor`` |
+----------+---------------------+
| ``mew``  | ``markeredgewidth`` |
+----------+---------------------+

Error-Bar-Only Parameters
~~~~~~~~~~~~~~~~~~~~~~~~~

``ErrorPlotConfig`` and ``epc`` also accept:

+----------------+---------------------+
| Alias          | Full parameter name |
+================+=====================+
| ``ecolor``     | ``ecolor``          |
+----------------+---------------------+
| ``elinewidth`` | ``elinewidth``      |
+----------------+---------------------+
| ``capsize``    | ``capsize``         |
+----------------+---------------------+
| ``capthick``   | ``capthick``        |
+----------------+---------------------+

Scatter Parameters
~~~~~~~~~~~~~~~~~~

+--------+---------------------+
| Alias  | Full parameter name |
+========+=====================+
| ``c``  | ``color``           |
+--------+---------------------+
| ``s``  | ``s``               |
+--------+---------------------+
| ``ec`` | ``edgecolors``      |
+--------+---------------------+
| ``fc`` | ``facecolors``      |
+--------+---------------------+

Error Band Parameters
~~~~~~~~~~~~~~~~~~~~~

+--------+---------------------+
| Alias  | Full parameter name |
+========+=====================+
| ``c``  | ``color``           |
+--------+---------------------+
| ``ec`` | ``edgecolor``       |
+--------+---------------------+
| ``lw`` | ``linewidth``       |
+--------+---------------------+
| ``ls`` | ``linestyle``       |
+--------+---------------------+

``hatch``, ``interpolate``, and ``step`` pass through under their own names.

Histogram Parameters
~~~~~~~~~~~~~~~~~~~~

``hgc``, ``HistogramConfig.populate()`` and a plain ``dict`` passed as ``hist_config`` all resolve:

+--------+---------------------+
| Alias  | Full parameter name |
+========+=====================+
| ``c``  | ``color``           |
+--------+---------------------+
| ``lw`` | ``linewidth``       |
+--------+---------------------+
| ``ec`` | ``edgecolor``       |
+--------+---------------------+
| ``fc`` | ``facecolor``       |
+--------+---------------------+

``ec``, ``fc`` and ``lw`` are matplotlib's own aliases for patch properties; ``c`` is plotez's shorthand for ``color``
(matplotlib's ``hist`` has no ``c``). ``bins``, ``density``, ``histtype``, ``alpha``, ``orientation``,
``cumulative``, and ``hatch`` pass through under their own names, and any other matplotlib keyword (``ls``, ``rwidth``,
``log``, ...) is forwarded unchanged.

Bar Parameters
~~~~~~~~~~~~~~

``BarPlotConfig``, ``bpc`` and a plain ``dict`` passed as ``bar_config`` to ``plot_bar`` / ``plot_barh`` all accept
the same aliases (``populate()`` resolves them for the dict form):

+--------+---------------------+
| Alias  | Full parameter name |
+========+=====================+
| ``c``  | ``color``           |
+--------+---------------------+
| ``fc`` | ``color``           |
+--------+---------------------+
| ``ec`` | ``edgecolor``       |
+--------+---------------------+
| ``lw`` | ``linewidth``       |
+--------+---------------------+

``c`` and ``fc`` mean the same thing here, so giving both raises a ``TypeError``.

``color``, ``alpha``, ``width``, ``align``, ``capsize``, ``ecolor``, and ``hatch`` pass through under their own
names. ``color``, ``edgecolor``, ``linewidth``, ``alpha``, ``width``, and ``hatch`` also accept a ``list`` to style
each bar individually.
