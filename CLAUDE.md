# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

`strutils` is a small, single-module Python library of string helper functions. The entire library is `strutils.py`; tests live in `test_strutils.py`.

## Commands

- Run tests: `pytest`
- Run a single test: `pytest test_strutils.py::test_is_palindrome_true`

There is no build step, linter config, or packaging metadata in this repo — it's plain Python files run directly via pytest.

## Architecture

- `strutils.py` — all library functions, each a standalone, pure function with no shared state or dependencies between them (`is_palindrome`, `count_vowels`, `title_case`).
- `test_strutils.py` — one test per behavior, imports directly from `strutils`.

Given the size of the codebase, there is no deeper structure to navigate — each function is self-contained and can be understood by reading it in isolation.
