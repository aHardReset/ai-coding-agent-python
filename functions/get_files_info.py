from pathlib import Path
from typing import Generator
from functions.misc import supress_errors
from google.genai import types

excluded = [
    "__pycache__"
]

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def get_tree(path: Generator[Path, None, None], files: list, depth: int):
    indent = " " * depth
    for file in path:
        if file.name in excluded:
            continue
        stat = file.stat()
        files.append(
            f"{indent}- {file.name}: file_size={stat.st_size} bytes, is_dir={file.is_dir()}"
        )
        if file.is_dir():
            get_tree(file.glob("*"), files, depth+2)


@supress_errors
def get_files_info(working_directory, directory=".") -> str:
    working_dir = Path.absolute(Path(working_directory))
    target_dir = (working_dir/directory).resolve()
    if not target_dir.is_relative_to(working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not target_dir.exists():
        return f'Error: "{directory}" is not a directory'

    files = []
    get_tree(target_dir.glob("*"), files, 0)
    return "\n".join(files)


if __name__ == "__main__":
    get_files_info("./", "calculator")
