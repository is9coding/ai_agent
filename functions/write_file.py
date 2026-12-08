import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_dir: str = os.path.abspath(working_directory)
        target_file_path: str = os.path.normpath(
            os.path.join(abs_working_dir, file_path)
        )
        valid_file_path: bool = abs_working_dir == os.path.commonpath(
            [abs_working_dir, target_file_path]
        )
        if not valid_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        # Check and create any intermediate dir, if exists do nothing function
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        with open(target_file_path, "w") as file:
            file.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except (OSError, TypeError, ValueError, FileExistsError, FileNotFoundError) as e:
        return f"Error: {e}"


schema_write_file: dict[str, object] = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Creates or overwrites a text file within the permitted working directory, creating parent directories as needed. Existing files are overwritten.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to create or overwrite. It must resolve within the permitted working directory.",
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write to the file.",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}
