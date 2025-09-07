import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    path = os.path.join(working_directory, file_path)
    file_p = os.path.abspath(path)
    abs_cwd = os.path.abspath(working_directory)

    if (os.path.commonpath([abs_cwd, file_p]) != abs_cwd):
      return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(file_path):
      return f'Error: File "{file_path}" not found.'

    try:
      results = subprocess.run(['python', file_path] + args, capture_output=True, text=True,  timeout=30, cwd=abs_cwd)
      stdout = results.stdout
      stderr = results.stderr
      no_output = (stdout.strip() == "") and (stderr.strip() == "")

      print('STDOUT:', stdout)
      print('STDERR:', stderr)
      exit_code = results.returncode
      if exit_code != 0:
          return f'Process exited with code {exit_code}\nSTDOUT:\n{stdout}\nSTDERR:\n{stderr}'
      if no_output:
          return 'No output produced'
      return f'STDOUT:\n{stdout}\nSTDERR:\n{stderr}'
    except subprocess.CalledProcessError as e:
      return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the specified python file with provided arguments if any, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to file, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Array of arguments to execute the specified python file with.",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
    ),
)
