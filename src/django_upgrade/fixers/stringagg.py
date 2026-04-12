"""
Rewrite imports of StringAgg from django.contrib.postgres.aggregates to django.db.models,
wrapping string literal delimiter arguments in Value(), but only if all StringAgg calls
in the file have safe delimiter arguments:
https://docs.djangoproject.com/en/dev/releases/6.0/#models
"""

from __future__ import annotations

import ast
from collections.abc import Iterable
from functools import partial
from weakref import WeakKeyDictionary

from tokenize_rt import Offset, Token

from django_upgrade.ast import ast_start_offset, is_rewritable_import_from
from django_upgrade.data import Fixer, State, TokenFunc
from django_upgrade.tokens import update_import_modules

fixer = Fixer(
    __name__,
    min_version=(6, 0),
)


do_rewrite: WeakKeyDictionary[ast.Module, bool] = WeakKeyDictionary()








