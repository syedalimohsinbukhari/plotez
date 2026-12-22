Installation
============

Requirements
------------

PlotEZ requires **Python 3.10 or later** and the following runtime dependencies:

* `matplotlib <https://matplotlib.org>`_ – core plotting engine
* `numpy <https://numpy.org>`_ – numerical array support

.. deprecated:: 0.5.0

   Support for Python 3.10, which no longer receives security updates.
   It still works in all 0.5 releases, with a ``FutureWarning`` on import.
   plotez 0.6 will require Python 3.11 or later; on Python 3.10, ``pip`` will keep installing the latest 0.5 release.

Installing from PyPI
--------------------

Using ``pip``:

.. code-block:: bash

   pip install plotez

Using ``uv``:

.. code-block:: bash

   uv add plotez

Installing from Source
----------------------

Using ``pip``:

.. code-block:: bash

   git clone https://github.com/syedalimohsinbukhari/plotez.git
   cd plotez
   pip install -e .

Using ``uv``:

.. code-block:: bash

   git clone https://github.com/syedalimohsinbukhari/plotez.git
   cd plotez
   uv sync

Development Installation
------------------------

Using ``pip`` (requires pip 25.1 or newer for dependency-group support):

.. code-block:: bash

   git clone https://github.com/syedalimohsinbukhari/plotez.git
   cd plotez
   pip install -e . --group dev

Using ``uv`` (recommended):

.. code-block:: bash

   git clone https://github.com/syedalimohsinbukhari/plotez.git
   cd plotez
   uv sync --group dev

This installs the following additional tools:

+---------------------+------------------------------------------+
| Package             | Purpose                                  |
+=====================+==========================================+
| pytest              | Testing framework                        |
+---------------------+------------------------------------------+
| pytest-cov          | Coverage reporting                       |
+---------------------+------------------------------------------+
| mypy                | Static type checking                     |
+---------------------+------------------------------------------+
| black               | Code formatting                          |
+---------------------+------------------------------------------+
| isort               | Import sorting                           |
+---------------------+------------------------------------------+
| flake8              | Style linting                            |
+---------------------+------------------------------------------+
| pydocstyle          | Docstring linting                        |
+---------------------+------------------------------------------+
| pylint              | Additional static analysis (CI-enforced) |
+---------------------+------------------------------------------+
| pre-commit          | Git hook management                      |
+---------------------+------------------------------------------+
| sphinx              | Documentation generation                 |
+---------------------+------------------------------------------+
| sphinx-copybutton   | Copy-button for code blocks              |
+---------------------+------------------------------------------+
| pydata-sphinx-theme | pydata Sphinx theme                      |
+---------------------+------------------------------------------+
| myst-parser         | Markdown support in Sphinx               |
+---------------------+------------------------------------------+
| build               | PEP 517 package builder                  |
+---------------------+------------------------------------------+
| pyqt6               | Qt backend for interactive plt.show()    |
+---------------------+------------------------------------------+

Regenerating the Example Images
-------------------------------

The images in this documentation come from the scripts in ``examples/``.
From the repository root, regenerate all of them with:

.. code-block:: bash

   python run_examples.py

Up to four scripts run at the same time.
Use ``--jobs N`` to change that (``--jobs 1`` runs them one by one), and ``--help`` for the other options.

Verifying Installation
----------------------

.. code-block:: python

   import plotez
   print(plotez.__version__)
