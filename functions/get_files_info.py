import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path_work_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path_work_dir, directory))
        valid_target_dir = abs_path_work_dir == os.path.commonpath(
            [abs_path_work_dir, target_dir]
        )
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        target_dir_content = os.listdir(target_dir)
        for content in target_dir_content:
            print(
                f"{content}: file_size={os.path.getsize(os.path.join(target_dir, content))}, is_dir={os.path.isdir(os.path.join(target_dir, content))}"
            )

        return f'Success: "{directory}" is within the working directory'
    except (OSError, ValueError, TypeError) as e:
        return f"Error: {e}"


schema_get_files_info: dict[str, object] = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists the immediate contents of a directory within the permitted working directory. Prints each entry's size and whether it is a directory; does not recurse. If directory is omitted, lists the working directory itself.",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list, relative to the working directory. Defaults to '.' (the working directory itself).",
                },
            },
        },
    },
}
