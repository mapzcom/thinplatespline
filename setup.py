from setuptools import setup
from setuptools.extension import Extension

setup(
    name = "tps",
    version = "0.4",
    description='Thin plate spline transformation',
    author = "Oliver Tonnhofer",
    author_email = "olt@omniscale.de",
    license='MIT',
    packages=['tps', 'tps.test'],
    package_data={'tps.test': ['*.json']},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Operating System :: OS Independent",
        "Programming Language :: C",
        "Programming Language :: C++",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering",
    ],
    ext_modules=[
        Extension("tps._tps", ["tps/_tps.cpp", "tps/thinplatespline.cpp"], libraries=["stdc++"]),
    ],
)
