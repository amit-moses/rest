import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.settings")

import project.settings as s


def _csv(name):
    return [v.strip() for v in os.environ.get(name, "").split(",") if v.strip()]


# Allow the Vercel domains without editing project/settings.py.
# Extra values (comma separated) via env vars:
#   EXTRA_ALLOWED_HOSTS, EXTRA_CORS_ORIGINS
s.ALLOWED_HOSTS = list(s.ALLOWED_HOSTS) + [".vercel.app"] + _csv("EXTRA_ALLOWED_HOSTS")
s.CORS_ALLOWED_ORIGINS = list(s.CORS_ALLOWED_ORIGINS) + _csv("EXTRA_CORS_ORIGINS")

from project.wsgi import application

app = application
