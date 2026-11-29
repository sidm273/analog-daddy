"""
Utilities to work with S-expression


Notes
-----
S-expression is a beautiful and elegent concept. It is unfortunate that
I learnt about them when learning the worst programming language ever:
Cadence® SKILL®. It supports both the C-style notation like
``func( arg1 arg2 )`` and standard S-expression notation like
``(func arg1 arg2)``. Due to this and many other reasons it is a pile of
shit.

This clusterfuck also means that, you cannot utilize any exisiting lisp
related tooling for formatting, linting, indentation etc.
"""

from collections.abc import Callable
from functools import wraps

from sexpdata import Symbol, dumps


def quote_kwarg[**Parameters, ReturnType](
    fn: Callable[Parameters, ReturnType],
) -> Callable[Parameters, ReturnType]:
    r"""
    Temporarily disable question-mark escaping while calling a function.

    Parameters
    ----------
    fn : Callable[Parameters, ReturnType]
        Function to wrap, preserving its parameters and return type.

    Returns
    -------
    Callable[Parameters, ReturnType]
        Wrapper that restores question-mark escaping even if the call
        fails.

    Notes
    -----
    This changes sexpdata's global Symbol escape table during the call.

    Examples
    --------
    >>> dumps(Symbol("?width"))
    '\\?width'
    >>> @quote_kwarg
    ... def emit() -> str:
    ...     return dumps(Symbol("?width"))
    >>> emit()
    '?width'
    >>> dumps(Symbol("?width"))
    '\\?width'
    >>> @quote_kwarg
    ... def fail() -> None:
    ...     raise ValueError("serialization failed")
    >>> fail()
    Traceback (most recent call last):
        ...
    ValueError: serialization failed
    >>> dumps(Symbol("?width"))
    '\\?width'
    """

    @wraps(fn)
    def wrapper(
        *args: Parameters.args, **kwargs: Parameters.kwargs
    ) -> ReturnType:
        """
        Call the wrapped function with question-mark escaping disabled.
        """
        Symbol._lisp_quoted_specials.remove(("?", r"\?"))
        try:
            return fn(*args, **kwargs)
        finally:
            # order doesn't matter, just that "\" should be the first entry.
            Symbol._lisp_quoted_specials.append(("?", r"\?"))

    return wrapper


@quote_kwarg
def skill_dumps(obj: object, **kwargs: str | bool) -> str:
    r"""
    Serialize an object without escaping SKILL keyword question marks.

    A decorator is absolutely neccessary here since it safely mutates
    the global behviour of ``Symbol``.

    Parameters
    ----------
    obj : object
        Python object to serialize with :func:`sexpdata.dumps`.
    **kwargs : str | bool
        Serializer options forwarded unchanged to
        :func:`sexpdata.dumps`, such as ``false_as="nil"`` or
        ``pretty_print=True``.

    Returns
    -------
    str
        SKILL S-expression.

    Examples
    --------
    >>> skill_dumps(True)
    't'
    >>> skill_dumps(False)
    '()'
    >>> skill_dumps(False, false_as="nil")
    'nil'
    >>> expression = [Symbol("ddList"), Symbol("?width"), 1.5]
    >>> dumps(expression)
    '(ddList \\?width 1.5)'
    >>> skill_dumps(expression)
    '(ddList ?width 1.5)'
    """
    return dumps(obj, **kwargs)
