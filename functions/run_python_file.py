from pathlib import Path
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to executes, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Content to overwrite",
                items=types.Schema(
                    type=types.Type.OBJECT,
                    properties={
                        "extra": types.Schema(
                            type=types.Type.STRING,
                            description="Each part of arguments to send to the program Stdin"
                        )
                    }
                )
            )
        },
        required=["file_path"]
    ),
)


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    working_dir = Path.absolute(Path(working_directory))
    target_file = (working_dir/file_path).resolve()
    if not target_file.is_relative_to(working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not target_file.is_file():
        return f'Error: "{file_path}" does not exist or is not a regular file'
    if target_file.suffix != ".py":
        return f'Error: "{file_path}" is not a Python file'

    run_args = [f"uv", "run", str(target_file), ]
    run_args.extend(args) if args else ...
    completed_process = subprocess.run(args=run_args, text=True)

    output = ""

    if completed_process.returncode != 0:
        output += f"Process exited with code {completed_process.returncode}"

    if completed_process.stdout == "" and completed_process.stderr == "":
        output += "No output produced"
    else:
        output += f"STDOUT: {completed_process.stdout} \n"
        output += f"STDERR: {completed_process.stderr} \n"
        ...

    return output
