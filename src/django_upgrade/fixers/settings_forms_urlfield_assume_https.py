"""
The FORMS_URLFIELD_ASSUME_HTTPS setting was removed:
https://docs.djangoproject.com/en/dev/releases/6.0/#features-removed-in-6-0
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
    min_version=(6, 0),
    condition=lambda state: state.looks_like_settings_file,
)


