import os

schema_get_files_info = {
	"name": "get_files_info",
	"description": "Lists files in a specified directory relative to the working directory, showcasing file size and directory status. Use this to show what files or directories are present in a parent directory.",
	"parameters": {
		"type": "object",
		"properties": {
			"directory": {
				"type": "string",
				"description": "Directory path to list files from, relative to the working directory (default is '.' if no directory is specified)",
			},
		},
	},
}

def get_files_info(working_directory, directory="."):
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

		valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

		if not valid_target_dir:
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
		if not os.path.isdir(target_dir):
			return f'Error: "{directory}" is not a directory'

		lines = []

		for item in os.listdir(target_dir):
			item_path = os.path.join(target_dir, item)
			size = os.path.getsize(item_path)
			is_dir = os.path.isdir(item_path)

			line = f"- {item}: file_size={size} bytes, is_dir={is_dir}"
			lines.append(line)

		return "\n".join(lines)
	except Exception as e:
		return f"Error: {e}"
