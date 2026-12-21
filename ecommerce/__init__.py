from django.db.backends.base.base import BaseDatabaseWrapper

# Disable database version check for Django
BaseDatabaseWrapper.check_database_version_supported = lambda self: None