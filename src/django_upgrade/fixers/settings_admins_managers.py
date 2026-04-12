"""
Rewrite the ADMINS and MANAGERS settings to change lists of tuples to lists of strings:
https://docs.djangoproject.com/en/6.0/releases/6.0/#positional-arguments-in-django-core-mail-apis:~:text=Setting%20ADMINS%20or%20MANAGERS
"""

from __future__ import annotations

import ast
from collections.abc import Iterable
from functools import partial

from tokenize_rt import Offset, Token

from django_upgrade.ast import ast_start_offset
from django_upgrade.data import Fixer, State, TokenFunc
from django_upgrade.tokens import find_first_token, find_last_token

fixer = Fixer(
    __name__,
    min_version=(6, 0),
    condition=lambda state: state.looks_like_settings_file,
)




