import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        #raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    print(f"DEBUG: checking target_dir={target_dir}, exists={os.path.exists(target_dir)}, isdir={os.path.isdir(target_dir)}")
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
        #raise Exception(f'Error: "{directory}" is not a directory')
    
    contents = os.listdir(target_dir)
    #print(f"Working directory:\n  {target_dir}\n\nFiles:")
    
    output = ("Working directory:\n"
              f"  {target_dir}"
              "\n"
              "\n"
              "Files:\n")
    output += "".join(
        list(
            map(
                lambda file: (f"  - {file}: "
                              f"file_size={os.path.getsize(os.path.join(target_dir, file))} bytes"
                              f", is_dir={os.path.isdir(os.path.join(target_dir, file))}\n"),
                contents)
            )
        )
    
    return output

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

if __name__ == "__main__":
    test_cases=[
        get_files_info("calculator", "."),
        get_files_info("calculator", "pkg"),
        get_files_info("calculator", "/bin"),
        get_files_info("calculator", "../"),
    ]

    for case in test_cases:
        print(case)