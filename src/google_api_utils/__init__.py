# src/google_api_utils/__init__.py

from .google_api_utils import get_google_api_key, GoogleAPIKeyError

# This makes it possible to do:
# from google_api_utils import get_google_api_key
#
# Instead of the longer:
# from google_api_utils.google_api_utils import get_google_api_key
