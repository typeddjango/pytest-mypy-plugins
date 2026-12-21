# Version history

## Unreleased

### Features

- Show mypy's output, including the traceback, in the failure message
  when mypy crashes, #46

### Bugfixes

- Fixed key validation in `parse_parametrized`, #219
- Support `mypy@2.5.0`


## 4.1.0

### Features

- Added a `marks` field to test cases, applying pytest markers so cases can be
  selected with `pytest -m <marker>`, #32
- Adds official `python3.15` support, #206
- Support `mypy@2.4.0`

### Bugfixes

- Remove fspath argument from `YamlTestFile.from_parent`, #195
- Isolate mypy cache per `pytest-xdist` worker, #196
- Include tests in the distribution, #204


## 4.0.2

### Bugfixes

- Fixed cache closing logic on older mypy versions, #188


## 4.0.1

### Bugfixes

- Fixed `sqlite3` mypy's cache contamination, #186


## 4.0.0

### Bugfixes

- *Breaking*: Errors are now ignored in site-packages by default. The `--mypy-only-local-stub` flag
  has been removed and replaced with `--mypy-no-silence-site-packages` which can be used to restore
  the previous behavior if needed. This change was made to avoid errors being raised when enabling
  certain mypy options, e.g. the `explicit-override` error code or the `--disallow-subclassing-any`
  flag, which resulted in violations due to these not being supported with the stubs provided by
  typeshed for the standard library. In addition, this affected other error codes or flags for some
  third-party libraries in django-stubs.
- *Breaking*: When running in a subprocess (the default), `PYTHONPATH` is no longer set. With the
  above change, violations would still be raised in the main module for a test case, but those that
  were flagged in imported modules would no longer be raised. This was because these modules were
  being added to `PYTHONPATH` which caused mypy to treat them as belonging in site-packages and not
  as part of the first-party package. The new `--mypy-modify-pythonpath` flag can be used to revert
  to the previous behavior if needed.


## 3.3.0

### Features

- Drops `python3.9` supports
- Adds official `python3.14` support
- Allow `--mypy-testing-base` to be relative
  by resolving `execution_path` before `cd`, #168

### Bugfixes

- Fixes how `__line__` attribute is set, #181
- Remove cache files created for namespace packages, #180


## 3.2.0

### Features

- Drops `python3.8` support
- Adds official `python3.13` support

### Bugfixes

- Fixes regex for colon output `:`, #155
- Fixes internal error with `TraceLastReprEntry`, #154


## 3.1.2

### Bugfixes

- Fix joining `toml` configs with `[[mypy.overrides]]`


## 3.1.1

### Bugfixes

- Make sure that schema is open by default: only check existing fields
- Add `--mypy-schema-closed` option to check schemas with no extra fields


## 3.1.0

### Features

- Add `python3.12` support
- Add `mypy@1.8.0` support
- Add schema definition


## 3.0.0

### Features

- *Breaking*: Drop python3.7 support
- Add `pyproject.toml` config file support with `--mypy-pyproject-toml-file` option

### Bugfixes

- Add `tox.ini` file to `sdist` package
- Add `requirements.txt` file to `sdist` package
- Add `pyproject.toml` file to `sdist` package


## 2.0.0

### Features

- Use `jinja2` instead of `chevron` for templating
- Allow parametrizing `mypy_config` field in tests
- Bump minimal `mypy` and `pytest` versions

### Bugfixes

- Also include `mypy.ini` and `pytest.ini` to `sdist` package


## Version 1.11.1

### Bugfixes

- Adds `tests/` subfolder to `sdist` package


## Version 1.11.0

### Features

- Adds `python3.11` support and promise about `python3.12` support
- Removes `pkg_resources` to use `packaging` instead


## Version 1.10.1

### Bugfixes

- Removes unused dependencies for `python < 3.7`
- Fixes compatibility with pytest 7.2, broken due to a private import from
  `py._path`.


## Version 1.10.0

### Features

- Changes how `mypy>=0.970` handles `MYPYPATH`
- Bumps minimal `mypy` version to `mypy>=0.970`
- Drops `python3.6` support


## Version 1.9.3

### Bugfixes

- Fixes `DeprecationWarning` for using `py.LocalPath` for `pytest>=7.0` #89


## Version 1.9.2

### Bugfixes

- Removes usages of `distutils` #71
- Fixes multiline messages #66
- Fixes that empty output test cases was almost ignored #63
- Fixes output formatting for expected messages #66


## Version 1.9.1

## Bugfixes

- Fixes that `regex` and `dataclasses` dependencies were not listed in `setup.py`


## Version 1.9.0

## Features

- Adds `regex` support in matching test output
- Adds a flag for expected failures
- Replaces deprecated `pystache` with `chevron`

## Misc

- Updates `mypy`


## Version 1.8.0

We missed this released by mistake.


## Version 1.7.0

### Features

- Adds `--mypy-only-local-stub` CLI flag to ignore errors in site-packages


## Version 1.6.1

### Bugfixes

- Changes how `MYPYPATH` and `PYTHONPATH` are calculated. We now expand `$PWD` variable and also include relative paths specified in `env:` section


## Version 1.6.0

### Features

- Adds `python3.9` support
- Bumps required version of `pytest` to `>=6.0`
- Bumps required version of `mypy` to `>=0.790`

### Misc

- Moves from Travis to Github Actions


## Version 1.5.0

### Features

- Adds `PYTHONPATH` and `MYPYPATH` special handling
