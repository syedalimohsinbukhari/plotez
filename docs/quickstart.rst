Quick Start Guide
=================

This guide covers the shortest path from installing ``plotez`` to creating line, scatter, and dual-axis plots.
Every example corresponds to a runnable script in the ``examples/`` directory.

.. toctree::
   :hidden:
   :maxdepth: 1

   quickstart_child/error_visualization
   quickstart_child/multi_panel_layouts
   quickstart_child/configuration_validation
   quickstart_child/data_workflows
   quickstart_child/styling

.. contents:: Sections
   :local:
   :depth: 1

----

Minimal Example
---------------

The absolute minimum code to produce a labeled plot.
Pass ``x_label``, ``y_label``, and ``plot_title`` for axis and title labels.
Axis labels you leave out get a short default (``X``, ``Y``, ``Counts``, ...); there is no default title.

.. literalinclude:: ../examples/rtd_images/RTD_E1_simple.py
   :language: python
   :lines: 3-11

.. image:: ../examples/rtd_images/RTD_E1_simple.png

----

Custom Labels
-------------

Replace auto-generated labels with meaningful scientific ones.
``data_label`` appears in the legend; all label strings support LaTeX notation (e.g. ``r'$\sin(x)$'``).

.. literalinclude:: ../examples/rtd_images/RTD_E2_custom_labels.py
   :language: python
   :lines: 3-18

.. image:: ../examples/rtd_images/RTD_E2_custom_labels.png

----

Scatter Plot
------------

Pass ``is_scatter=True`` to switch from a line to a scatter plot: same function, same parameters, one flag.

.. literalinclude:: ../examples/rtd_images/RTD_E3_scatter_plot.py
   :language: python
   :lines: 3-15

.. image:: ../examples/rtd_images/RTD_E3_scatter_plot.png

----

Dual Axes
---------

``plot_xyy`` draws two y-datasets against the same x-data, each with its own y-axis. ``plot_xxy`` does the same for two
x-datasets sharing the y-data. Both return ``(primary_axis, secondary_axis)`` and combine the two series in one legend.

.. literalinclude:: ../examples/ex_images/README_E3_dual_y_axis.py
   :language: python
   :lines: 3-14

.. image:: ../examples/ex_images/README_E3_dual_y_axis.png

To style the two series separately, give ``plot_config`` a list with one value per series, for example
``lpc(c=["crimson", "gold"], ls=["--", "-."])``.

----

Continue Learning
-----------------

* :doc:`quickstart_child/error_visualization` covers error bars, asymmetric errors, and error bands.
* :doc:`quickstart_child/multi_panel_layouts` covers two-panel figures, arbitrary grids, shared axes, layout management, and return shapes.
* :doc:`quickstart_child/configuration_validation` covers reusable config objects, shorthand helpers, exceptions, validation, labels on an existing axis, and label collections.
* :doc:`quickstart_child/data_workflows` covers histograms, density plots, bar plots, two-column files, and integration with existing matplotlib axes.
* :doc:`quickstart_child/styling` covers plotez's opt-in styling convention and the two ways to enable it.
* :doc:`api` contains complete function signatures and parameter details.
