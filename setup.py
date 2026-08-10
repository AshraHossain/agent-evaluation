"""Back-compat shim for tools that still invoke `python setup.py`.

All package metadata (name, version, dependencies, entry points,
classifiers, etc.) is declared in pyproject.toml under [project], which is
the source of truth as of the UV migration. Keeping any of those fields
here too would make setuptools error out on duplicate static/dynamic
metadata, so this file intentionally does nothing but call setup().
"""

from setuptools import setup

setup()
