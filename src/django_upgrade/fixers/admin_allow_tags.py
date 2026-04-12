"""
Drop lines that set `allow_tags` to `True` on functions.

https://docs.djangoproject.com/en/2.0/releases/2.0/#features-removed-in-2-0
"""

from __future__ import annotations

import ast
from collections.abc import Iterable
from functools import partial

from tokenize_rt import Offset

from django_upgrade.ast import ast_start_offset
from django_upgrade.data import Fixer, State, TokenFunc
from django_upgrade.tokens import erase_node

fixer = Fixer(
    __name__,
    min_version=(2, 0),
)


