import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
  try:
    abs_working_dir = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_working_dir, file_path))

    valid_target_path = (
        os.path.commonpath([abs_working_dir, target_path]) == abs_working_dir
    )
    if not valid_target_path:
      return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_path):
      return f'Error: "{file_path}" does not exist or is not a regular file'

    if not file_path.endswith(".py"):
      return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_path]
    if args:
      command.extend(args)

    completed = subprocess.run(
        command,
        cwd=abs_working_dir,
        capture_output=True,
        text=True,
        timeout=30,
    )

    parts = []
    if completed.returncode != 0:
      parts.append(f"Process exited with code {completed.returncode}")

    if not completed.stdout and not completed.stderr:
      parts.append("No output produced")
    else:
      if completed.stdout:
        parts.append(f"STDOUT:\n{completed.stdout.rstrip()}")
      if completed.stderr:
        parts.append(f"STDERR:\n{completed.stderr.rstrip()}")

    return "\n".join(parts)

  except Exception as e:
    return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python (.py) file relative to the working directory with optional command-line arguments and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Optional list of command-line arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}