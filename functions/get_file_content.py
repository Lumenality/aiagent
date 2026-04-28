import os
from google.genai import types
from config import MAX_CHARS
def get_file_content(working_directory, file_path):
    
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

    if not valid_target_file:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    # Quick little sanity DEBUG
    print(f"DEBUG: checking file_path={file_path}, exists={os.path.exists(file_path)}, isdir={os.path.isdir(target_file)}")

    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    with open(target_file) as f:
        content = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
        if f.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    return content

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets content in a specified file relative to the working directory, providing contents of said file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file to read from, relative to the working directory (does not have a default)",
            ),
        },
    ),
)

if __name__ == "__main__":
    test_cases=[
        get_file_content("calculator", "lorem.txt"),
        get_file_content("calculator", "main.py"),
        get_file_content("calculator", "pkg/calculator.py"),
        get_file_content("calculator", "/bin/cat"), # (this should return an error string)
        get_file_content("calculator", "pkg/does_not_exist.py"), # (this should return an error string)
    ]

    for case in test_cases:
        print(case)