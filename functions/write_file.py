import os
from google.genai import types

def write_file(working_directory, file_path, content):
  try:
    path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(path)
    abs_cwd = os.path.abspath(working_directory)

    if (os.path.commonpath([abs_cwd, abs_path]) != abs_cwd):
      return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_path):
      os.makedirs(os.path.dirname(abs_path), exist_ok=True)

    with open(abs_path, 'w') as f:
      f.write(content)
      return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

  except Exception as e:
    return f'Error: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite the specified file with the provided content, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to file, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write the file with.",
            ),
        },
    ),
)
