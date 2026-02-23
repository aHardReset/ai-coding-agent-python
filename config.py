import os

TOOL_GET_FILE_CONTENT_MAX_CHARS = int(
    os.environ.get("TOOL_GET_FILE_CONTENT_MAX_CHARS", "10000"))
ERROR_PREFIX = os.environ.get("ERROR_PREFIX", "Error:")
