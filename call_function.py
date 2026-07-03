from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

available_functions = [
	{
		"type": "function",
		"function": schema_get_files_info,
	},
	{
		"type": "function",
		"function": schema_get_file_content,
	},
	{
		"type": "function",
		"function": schema_run_python_file,
	},
	{
		"type": "function",
		"function": schema_write_file,
	},
]
