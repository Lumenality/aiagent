import os
from google.genai import types
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        # will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        # print(f"DEBUG: checking target_file={target_file}, exists={os.path.exists(target_file)}, isdir={os.path.isdir(target_file)}")
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
            #raise Exception(f'Error: "{directory}" is not a directory')

        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        cmd = ["python", target_file]
        if args:
            cmd.extend(args)
            
        result = subprocess.run(
            cmd,
            cwd = working_dir_abs,
            capture_output = True,
            text = True,
            timeout = 30,
        )
        pieces = []
        
        if result.returncode != 0:
            pieces.append(f'Process exited with code {result.returncode}')
        if result.stdout == "" and result.stderr == "":
            pieces.append("No output produced")
        if result.stdout != "":
            pieces.append(f"STDOUT:\n{result.stdout}")
        if result.stderr != "":
            pieces.append(f"STDERR:\n{result.stderr}")

        return "\n".join(pieces)

    except Exception as e:
        return f'Error: executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Gets specified file relative to the working directory, running said file (if it is an existing .py file)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file to read from, relative to the working directory (does not have a default)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of arguments to pass along to the subprocess running the python file, inputting them to the subprocess with cmd.extend(args)",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)

if __name__ == "__main__":
    test_cases=[
        run_python_file("calculator", "test_run.py"),

    ]

    for case in test_cases:
        print(case)