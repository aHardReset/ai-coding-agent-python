from pathlib import Path
from config import TOOL_GET_FILE_CONTENT_MAX_CHARS
from functions.misc import supress_errors

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Outputs the content of the specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get the content from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"]
    ),
)


@supress_errors
def get_file_content(working_directory: str, file_path: str) -> str:
    working_dir = Path.absolute(Path(working_directory))
    target_file = (working_dir/file_path).resolve()
    if not target_file.is_relative_to(working_dir):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    if not target_file.exists() or not target_file.is_file():
        return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(target_file, 'r') as f:
        context = f.read(TOOL_GET_FILE_CONTENT_MAX_CHARS)
        if f.read(1).strip() != '':
            context += f'[...File "{file_path}" truncated at {TOOL_GET_FILE_CONTENT_MAX_CHARS} characters]'
    return context
