import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_working_dir: str = os.path.abspath(working_directory)
        target_file_path: str = os.path.normpath(
            os.path.join(abs_working_dir, file_path)
        )
        valid_file_path: bool = abs_working_dir == os.path.commonpath(
            [abs_working_dir, target_file_path]
        )
        print(target_file_path)
        if not valid_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python3", target_file_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(
            command,
            cwd=abs_working_dir,
            capture_output=True,
            timeout=30,
            text=True,
            check=True,
        )
        output_str = ""
        output_str += f"Process exited with code {completed_process.returncode}.\n"
        if not completed_process.stdout and not completed_process.stderr:
            output_str += "No output produced.\n"
        else:
            if completed_process.stdout:
                output_str += f"STDOUT: {completed_process.stdout}.\n"
            if completed_process.stderr:
                output_str += f"STDERR: {completed_process.stderr}.\n"
        return output_str[0:-1]
    except (
        OSError,
        TypeError,
        ValueError,
        TimeoutError,
        subprocess.CalledProcessError,
    ) as e:
        return f"Error: {e}"


schema_run_python_file: dict[str, object] = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python file within the permitted working directory with optional command-line arguments. Captures the program's stdout and stderr and returns them with its exit status. Execution times out after 30 seconds; errors are returned if the file cannot be run or exits unsuccessfully.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run. It must resolve within the permitted working directory.",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional command-line arguments to pass to the Python file.",
                },
            },
            "required": ["file_path"],
        },
    },
}
