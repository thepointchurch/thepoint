from pathlib import Path

from django.utils.csp import CSP

from upperroom.settings import *  # NOQA: F403 pylint: disable=wildcard-import,unused-wildcard-import

BASE_DIR = Path(__file__).resolve(strict=True).parent
TEMPLATES[0]["DIRS"] = [BASE_DIR / "templates"] + TEMPLATES[0]["DIRS"]  # NOQA: F405 pylint: disable=undefined-variable
STATICFILES_DIRS = (BASE_DIR / "static",)

ROOT_URLCONF = "thepoint.urls"

LANGUAGE_CODE = "en-au"
TIME_ZONE = "Australia/Brisbane"

WEBMASTER_EMAIL = "webmaster@thepoint.org.au"
DIRECTORY_EMAIL = "directory@thepoint.org.au"
ROSTER_EMAIL = "roster@thepoint.org.au"
DEFAULT_FROM_EMAIL = WEBMASTER_EMAIL

SECURE_CSP["frame-src"] = [  # NOQA: F405
    CSP.SELF,
    "https://www.youtube-nocookie.com/embed/",
    "https://calendar.google.com/calendar/",
]
SECURE_CSP["img-src"].append("https://thepoint.safeministrycheck.com.au/verify/")

LOCALE_PATHS = (BASE_DIR / "locale",)

SITE_METADATA_IMAGE = "style/image.jpg"

PASSWORD_HASHERS = (
    "thepoint.hashers.LiteArgon2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
    "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
    "django.contrib.auth.hashers.BCryptPasswordHasher",
)
