import os
from config import MAX_READ_LENGTH


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_working_dir: str = os.path.abspath(working_directory)
        target_file_path: str = os.path.normpath(
            os.path.join(abs_working_dir, file_path)
        )
        valid_file_path: bool = abs_working_dir == os.path.commonpath(
            [abs_working_dir, target_file_path]
        )
        if not valid_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path, "r") as file:
            file_content: str = file.read(MAX_READ_LENGTH)
            if file.read(1):
                file_content += (
                    f'[...File "{file_path}" truncated at {MAX_READ_LENGTH} characters]'
                )
        return file_content
    except (OSError, TypeError, ValueError) as e:
        return f"Error: {e}"


schema_get_file_content: dict[str, object] = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and returns the text content of a file within the permitted working directory. The file path is relative to the working directory, and content is truncated at MAX_READ_LENGTH characters.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory.",
                },
                "required": ["file_path"],
            },
        },
    },
}
