import os

SECRET_KEY = os.environ.get(
    "SECRET_KEY",
    "c340c698d44ef79547a86116caada38dbbfd8b55fa644fe077b34efb2a716b5d",
)

database_url = os.environ.get("DATABASE_URL")
if database_url:
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)
    SQLALCHEMY_DATABASE_URI = database_url
elif os.environ.get("VERCEL"):
    # Vercel functions have a read-only bundle filesystem; /tmp is writable for demo runs.
    SQLALCHEMY_DATABASE_URI = "sqlite:////tmp/trek.db"
else:
    SQLALCHEMY_DATABASE_URI = "sqlite:///trek.db"

SQLALCHEMY_TRACK_MODIFICATIONS = False
