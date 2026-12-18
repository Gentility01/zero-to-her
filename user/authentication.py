"""
JWT helpers for the custom ``user.User`` model.

simplejwt looks users up with ``get_user_model()`` (Django's built-in auth
user, which has integer ids). Our users live in ``user.User`` with UUID ids,
so we point simplejwt at that model instead.
"""

from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken

from user.models import User


def get_tokens_for_user(user):
    """Return a fresh refresh/access token pair for ``user``."""
    refresh = RefreshToken.for_user(user)
    return {"refresh": str(refresh), "access": str(refresh.access_token)}


class UserJWTAuthentication(JWTAuthentication):
    """
    Reads ``Authorization: Bearer <access token>`` and sets ``request.user``
    to the matching ``user.User``.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user_model = User


# Show the "Authorize" (Bearer token) button in /api/docs/ for this class too.
from drf_spectacular.contrib.rest_framework_simplejwt import SimpleJWTScheme  # noqa: E402


class UserJWTScheme(SimpleJWTScheme):
    target_class = UserJWTAuthentication
    name = "jwtAuth"
