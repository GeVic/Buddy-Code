import os
from google.genai import types

MAX_CHARS = 10000

def get_file_content(working_directory, file_p):
  try:
    path = os.path.join(working_directory, file_p)
    file_path = os.path.abspath(path)
    abs_cwd = os.path.abspath(working_directory)

    if (os.path.commonpath([abs_cwd, file_path]) != abs_cwd):
      return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if (not os.path.isfile(file_path)):
      return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(file_path, 'r') as file:
      file_content = file.read(MAX_CHARS + 1)
      truncated = len(file_content) > MAX_CHARS

      if truncated:
        file_content = file_content[:MAX_CHARS] + f'\nFile "{file_path}" truncated at 10000 characters'
      return file_content
  except Exception as e:
    return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the contents of the specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_p": types.Schema(
                type=types.Type.STRING,
                description="The path to file, relative to the working directory.",
            ),
        },
    ),
)
