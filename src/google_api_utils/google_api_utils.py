#!/usr/bin/env python3

import os

# --- Module-level Constants ---
GEMINI_API_KEY_FILE = "~/.config/gemini.token" # file to read token from
GEMINI_API_KEY_ENVVAR = "GOOGLE_API_KEY" # environment variable to get token from

class GoogleAPIKeyError(Exception):
    """Custom exception raised when the Google API key cannot be found."""
    pass

def get_google_api_key() -> str:
    """
    Find Google API key to use.

    Tries multiple methods in order:
    1. Environment variable (GEMINI_API_KEY)
    2. Configuration file (~/.config/google/api_key)

    Raises:
        GoogleAPIKeyError: If the Google API key cannot be found in one of
                           the supported locations.

    Returns:
        str: The found Google API key.
    """
    google_api_key = None

    # try environment variable first
    google_api_key = os.getenv(GEMINI_API_KEY_ENVVAR)
    if google_api_key:
        return google_api_key

    # try file next, continue if not found
    try:
        file_path = os.path.expanduser(GEMINI_API_KEY_FILE)
        with open(file_path, 'r') as f:
            google_api_key = f.read().strip()
            return google_api_key
    except FileNotFoundError:
        # File doesn't exist, which is expected if not configured this way.
        pass
    # don't catch other exceptions; those would be unexpected

    # NOTE: I would like to also support getting an API key from gnome keyring.  That would be an exercise for later.

    # raise an exception if we get this far without finding an API key
    if google_api_key is None:
        raise GoogleAPIKeyError(
            f"could not find Google API key. "
            f"Please set the ${GEMINI_API_KEY_ENVVAR} environment variable "
            f"or create the file '{GEMINI_API_KEY_FILE}'"
        )

    return google_api_key

# self-testign block
if __name__ == "__main__":
    """
    This block runs only when you execute the script directly,
    e.g., `python google_api_utils.py`. It's a great way to
    test the module's functionality.
    """
    print("--- Testing API Key Retrieval ---")
    try:
        api_key = get_google_api_key()
        print(f"Successfully found API key: ...{api_key[-4:]}") # Print last 4 chars for security
    except GoogleAPIKeyError as e:
        print(f"Error: {e}")
    print("--- Test Complete ---")

