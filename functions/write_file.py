import os

schema_write_file = {
	"name": "write_file",
	"description": "Writes provided content on a specified file, signals success with a message showcasing the file name and the number of characters writen onto it. Use this when asked to write, edit or make a file.",
	"parameters": {
		"type": "object",
		"properties": {
			"file_path": {
				"type": "string",
				"description": "Path to the File meant to be modified with the provided content, the path is relative to the working directory",
			},
			"content": {
				"type": "string",
				"description": "The string of provided content meant to replace the targeted file's previous state",
			},
		},
		"required": ["file_path", "content"],
	},
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_file = os.path.abspath(os.path.join(working_dir_abs, file_path))

		valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

		if not valid_target_file:
			return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
		if os.path.isdir(target_file):
			return f'Error: Cannot write to "{file_path}" as it is a directory'

		os.makedirs(os.path.dirname(target_file), exist_ok=True)

		with open(target_file, "w") as f:
			chars_wrote = f.write(content)
			if chars_wrote == len(content):
				return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

	except Exception as e:
		return f"Error: {e}"
