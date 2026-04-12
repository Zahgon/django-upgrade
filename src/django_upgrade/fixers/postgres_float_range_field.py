"""
Replace FloatRangeField with DecimalRangeField:
https://docs.djangoproject.com/en/2.2/releases/2.2/#features-deprecated-in-2-2
"""

from __future__ import annotations

import ast
from collections.abc import Iterable
from functools import partial

from tokenize_rt import Offset

from django_upgrade.ast import ast_start_offset, is_rewritable_import_from
from django_upgrade.data import Fixer, State, TokenFunc
from django_upgrade.tokens import find_and_replace_name, update_import_names

fixer = Fixer(
    __name__,
    min_version=(2, 2),
)

MODULES = frozenset(
    {
        "django.contrib.postgres.fields",
        "django.contrib.postgres.fields.ranges",
        "django.contrib.postgres.forms",
        "django.contrib.postgres.forms.ranges",
    }
)
NAME_MAP = {
    "FloatRangeField": "DecimalRangeField",
}




