from __future__ import annotations

import ast
import warnings
from typing import TYPE_CHECKING, Literal, cast

from tokenize_rt import Offset

if TYPE_CHECKING:
    from django_upgrade.data import State








TEST_CLIENT_REQUEST_METHODS = frozenset(
    (
        "request",
        "get",
        "post",
        "head",
        "options",
        "put",
        "patch",
        "delete",
        "trace",
    )
)




def is_passing_comparison(
    test: ast.Compare, state: State
) -> Literal["pass", "fail", None]:
    """
    Return whether the given ast.Compare node compares a version tuple with
    django.VERSION and would pass or fail for the current target version, or
    None if no match or cannot determine.
    """
    pass
