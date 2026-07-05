from functions.get_file_content import get_file_content, schema_get_file_content
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file
from collections.abc import Callable
import json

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

def call_function(tool_call, verbose: bool = False) -> dict:
	funct_name = tool_call.function.name
	funct_args = json.loads(tool_call.function.arguments or "{}")

	if verbose:
		print(f" - Calling function: {funct_name}({funct_args})")
	else:
		print(f" - Calling function: {funct_name}")

	funct_dict: dict[str, Callable[..., str]] = {
		"get_files_info": get_files_info,
		"get_file_content": get_file_content,
		"run_python_file": run_python_file,
		"write_file": write_file,
	}

	if funct_name not in funct_dict:
		return {
			"role": "tool",
			"tool_call_id": tool_call.id,
			"content": f"Error: Unknown function: {funct_name}",
	}

	funct_args["working_directory"] = "./calculator"

	result = funct_dict[funct_name](**funct_args)

	return {
		"role": "tool",
		"tool_call_id": tool_call.id,
		"content": result,
	}
