"""
Drop test skip decorators for old Django versions like:

import unittest

import django
import pytest
from django.test import TestCase

class ExampleTests(TestCase):
    @unittest.skipIf(django.VERSION < (5, 1), "Django 5.1+")
    def test_one(self):
        ...

    @unittest.skipUnless(django.VERSION >= (5, 1), "Django 5.1+")
    def test_two(self):
        ...

    @pytest.mark.skipif(django.VERSION < (5, 1), reason="Django 5.1+")
    def test_three(self):
        ...
"""

from __future__ import annotations

import ast
from collections.abc import Iterable
from functools import partial

from tokenize_rt import Offset

from django_upgrade.ast import ast_start_offset, is_passing_comparison
from django_upgrade.data import Fixer, State, TokenFunc
from django_upgrade.tokens import erase_decorator

fixer = Fixer(
    __name__,
    min_version=(0, 0),
)






