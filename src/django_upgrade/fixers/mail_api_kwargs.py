"""
Convert positional arguments to keyword arguments for Django email APIs:
https://docs.djangoproject.com/en/6.0/releases/6.0/#positional-arguments-in-django-core-mail-apis
"""

from __future__ import annotations

import ast
from collections.abc import Iterable
from functools import partial

from tokenize_rt import Offset, Token

from django_upgrade.ast import ast_start_offset
from django_upgrade.data import Fixer, State, TokenFunc
from django_upgrade.tokens import CODE, OP, find, parse_call_args

fixer = Fixer(
    __name__,
    min_version=(6, 0),
)


class APIConfig:
    __slots__ = ("new_posargs", "new_kwargs", "extra_kwargs")

    def __init__(
        self, new_posargs: int, new_kwargs: list[str], extra_kwargs: bool
    ) -> None:
        self.new_posargs = new_posargs
        self.new_kwargs = new_kwargs
        self.extra_kwargs = extra_kwargs


API_CONFIGS = {
    "get_connection": APIConfig(1, ["fail_silently"], True),
    "mail_admins": APIConfig(2, ["fail_silently", "connection", "html_message"], False),
    "mail_managers": APIConfig(
        2, ["fail_silently", "connection", "html_message"], False
    ),
    "send_mail": APIConfig(
        4,
        [
            "fail_silently",
            "auth_user",
            "auth_password",
            "connection",
            "html_message",
        ],
        False,
    ),
    "send_mass_mail": APIConfig(
        1, ["fail_silently", "auth_user", "auth_password", "connection"], False
    ),
    "EmailMessage": APIConfig(
        4,
        [
            "bcc",
            "connection",
            "attachments",
            "headers",
            "cc",
            "reply_to",
        ],
        False,
    ),
    "EmailMultiAlternatives": APIConfig(
        4,
        [
            "bcc",
            "connection",
            "attachments",
            "headers",
            "alternatives",
            "cc",
            "reply_to",
        ],
        False,
    ),
}

MESSAGE_MODULE_NAMES = frozenset({"EmailMessage", "EmailMultiAlternatives"})




def migrate_api_args(
    tokens: list[Token],
    i: int,
    *,
    api_config: APIConfig,
    num_posargs: int,
    convertible_posargs: int,
) -> None:
    """
    Convert excess positional arguments to keyword arguments for email functions.
    Only converts arguments beyond the allowed positional count.
    """
    pass
