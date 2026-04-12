"""
Rewrite calls to PostgreSQL aggregate functions to use 'order_by' argument instead of 'ordering':
https://docs.djangoproject.com/en/5.2/releases/5.2/#features-deprecated-in-5-2
"""

from __future__ import annotations

import ast
from collections.abc import Iterable
from functools import partial

from tokenize_rt import Offset

from django_upgrade.ast import ast_start_offset
from django_upgrade.data import Fixer, State, TokenFunc
from django_upgrade.tokens import replace

fixer = Fixer(
    __name__,
    min_version=(5, 2),
)


