import subprocess
import os

schema_run_python_file = {
	"name": "run_python_file",
	"description": "Executes a specified Python file within the working directory and returns its output. (stdout/stderr) Use this when you're asked to run, execute or test a script.",
	"parameters": {
		"type": "object",
		"properties": {
			"file_path": {
				"type": "string",
				"description": "Path to the Python file to execute, relative to the working directory",
			},
			"args": {
				"type": "array",
				"items": {
					"type": "string",
				},
				"description": "An optional list of command-line arguments to pass to the script",
			},
		},
		"required": ["file_path"],
	},
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_file = os.path.abspath(os.path.join(working_dir_abs, file_path))

		valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

		if not valid_target_file:
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
		if not os.path.isfile(target_file):
			return f'Error: "{file_path}" does not exist or is not a regular file'
		if not file_path.endswith(".py"):
			return f'Error: "{file_path}" is not a Python file'

		run_command = ["python", target_file]
		if args:
			run_command.extend(args)

		safe_env = {"PATH": os.environ.get("PATH", "")}
		proc_res = subprocess.run(
			run_command,
			cwd=working_dir_abs,
			env=safe_env,
			capture_output=True,
			text=True,
			timeout=30
		)

		output = ""
		if proc_res.returncode != 0:
			output += f"Process exited with code {proc_res.returncode}\n"
		if not proc_res.stdout and not proc_res.stderr:
			output += "No output produced\n"
		if proc_res.stdout:
			output += f"STDOUT: {proc_res.stdout}\n"
		if proc_res.stderr:
			output += f"STDERR: {proc_res.stderr}\n"

		return output

	except Exception as e:
		return f"Error: executing Python file: {e}"
