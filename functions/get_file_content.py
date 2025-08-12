import os

MAX_CHARS = 10000

def get_file_content(cwd, file_p):
  try:
    path = os.path.join(cwd, file_p)
    file_path = os.path.abspath(path)
    abs_cwd = os.path.abspath(cwd)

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
