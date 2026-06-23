import os

basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Base configuration for the application."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'change-this-secret')
    # Use an instance-local SQLite DB by default (instance/app.sqlite)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'instance', 'app.sqlite')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Additional config defaults can be added here
