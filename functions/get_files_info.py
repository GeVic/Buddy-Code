import os

def get_files_info(working_directory, directory='.'):
  try:
    path = os.path.join(working_directory, directory)
    abs_path = os.path.abspath(path)
    abs_cwd = os.path.abspath(working_directory)

    if (os.path.commonpath([abs_cwd, abs_path]) != abs_cwd):
      return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if (not os.path.isdir(abs_path)):
      return f'Error: "{directory}" is not a directory'

    ls = os.listdir(abs_path)
    result = []

    for content in ls:
      name = content.split('/')[-1]
      size = os.path.getsize(os.path.join(abs_path, content))
      is_dir = os.path.isdir(os.path.join(abs_path, content))
      result.append(f"     - {name}: file_size={size} bytes, is_dir={is_dir}")
    return '\n'.join(result)

  except Exception as e:
    return f'Error: {e}'
