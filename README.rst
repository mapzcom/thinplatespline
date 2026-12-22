TPS
===

MIT licensed Python library to create Thin-Plate-Splines from control points.

It uses code from the GDAL Warp API, but there is no dependency to GDAL.

::

  >>> from tps import from_control_points

  >>> t = from_control_points([
  ...   (0, 0, 50, 50),
  ...   (10, 10, 100, 100),
  ...   (0, 10, 70, 100)])
  >>> t.transform(4, 5)
  (72.0, 75.0)

  >>> t = from_control_points([
  ...   (0, 0, 50, 50),
  ...   (10, 10, 100, 100),
  ...   (0, 10, 70, 100)],
  ...   backwards=True)
  >>> t.transform(72, 75)
  (4.0, 5.0)

Release
-------

``tps/_tps.cpp`` is generated from ``tps/_tps.pyx`` and committed, so installing
does not need Cython. Regenerate it after changing ``_tps.pyx``, or when a new
Python version no longer compiles it::

  pip install cython==3.2.4 build
  cython -3 --cplus tps/_tps.pyx -o tps/_tps.cpp

Raise the version in ``setup.py`` and build ``dist/tps-<version>.tar.gz``::

  python -m build --sdist

Run the tests against the installed package, outside of the checkout::

  python -m unittest tps.test.test_tps
