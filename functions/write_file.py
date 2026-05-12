import os
from google.genai import types

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    # Will be True or False
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

    if not valid_target_file:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    # Creates folders for all parent folders in the path if the do not exist yet.
    os.makedirs(os.path.dirname(target_file),exist_ok=True)

    with open(target_file, "w") as f:
        try:
            f.write(content)
            return(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
        except Exception as e:
            return(e)
        
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes text to a specified file relative to the working directory, overwriting the existing contents of the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file to write to, relative to the working directory (does not have a default)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text to write to the file",
            ),
        },
    ),
)

if __name__ == "__main__":
    test_cases=[
        write_file("calculator", "test.md", "# THERE SHOULD BE TEXT IN HERE NOW"),
        write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        write_file("calculator", "/tmp/temp.txt", "this should not be allowed"),
    ]

    for case in test_cases:
        print(case)