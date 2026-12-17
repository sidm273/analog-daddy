---
name: analog-daddy
description: >
  Use when providing help and guidance for using `analog-daddy` python package.
  (imports `analog_daddy`, installs `analog-daddy`). It provides composable
  functions and classes for a variety of tasks to assist with analog integrated
  circuit design.
license: MIT
user-invocable: true
disable-model-invocation: true
compatibility: Requires uv, `analog-daddy[notebooks]` python package.
metadata:
  author: Sid L
  docs: https://sid555.com/analog-daddy/
---

# analog-daddy

This package installs as `analog-daddy`, imports as `analog_daddy`.

_Blocks_ or _components_ (often used interchangeably) in this document refer to
`functions` or `classes` available as a part `analog-daddy` package.

## Directory structure

- `references/*.py`: General examples.
- `references/notebook/`: Examples as marimo notebook with PEP723 metadata.

## Documentation

### Role of docstrings

1. Module, class, and function docstrings are **the single source of truth** and
   take priority over any other sources. Extra effort has been taken to keep the
   implementation and docstrings consistent, so don't question it unless
   **explicitly** asked to.
2. The docstrings follow `numpy` format.
3. Read docstrings progressively, stopping once you have enough information for
   the task. Skip the `Notes` section unless **explicitly** requested.
4. If a docstring is missing, utilize examples.

### Role of examples

1. Copy examples into user's workspace before editing or running.
2. This library provides reusable blocks as python functions, classes and
   snippets.
3. The instructions and examples on how to compose these blocks will be
   available at three locations to be fetched in the following order.
    - Module, function, class docstrings.
    - `references/*.py` provides example code composing the blocks. The
      docstrings within these files will provide instructions to follow.
    - `references/notebook/*.py` provides marimo notebooks, which will contain
      instructions in the form of markdown blocks. Use your available marimo
      notebook skills (e.g. `marimo-notebook`, `marimo-pair`) to interact with
      them. Fallback to `uv run marimo pair`. These notebooks contain the PEP723
      metadata which inlines dependencies.

## Usage

Most common usage scenarios will already be covered in the included examples or
docstrings. **Ensure** that you focus on reuse of the existing library
components rather than creating new ones.

Very few components need modification and some components are meant to be
inherited and composed. The docstrings will be explicit about this, if needed.
**Don't get too creative and eager** about creating new components.

In the **rarest** of circumstances you will encounter a novel usecase which
**justifies** a new component **AND** you cannot achieve the task without it.
Then present your case in < 5 lines and wait for user approval before
implementing.
