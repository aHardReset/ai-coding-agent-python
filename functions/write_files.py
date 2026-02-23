from functions.misc import supress_errors

from pathlib import Path
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Overwrites the content of a file with the input.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to overwrite the content from, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to overwrite"
            )
        },
        required=["file_path", "content"]
    ),
)


@supress_errors
def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_dir = Path.absolute(Path(working_directory))
    target_file = (working_dir/file_path).resolve()
    if not target_file.is_relative_to(working_dir):
        return f'Error: Cannot list "{target_file}" as it is outside the permitted working directory'
    if target_file.is_dir():
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    target_file.parent.mkdir(exist_ok=True, parents=True)
    target_file.touch(exist_ok=True)

    target_file.write_text(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
