import runpy
import sys
from pathlib import Path


workspace = Path(__file__).resolve().parent.parent
script = Path(sys.argv[1]).resolve()

try:
    relative_path = script.relative_to(workspace)
except ValueError as error:
    raise SystemExit(f"Select a Python file inside {workspace}") from error

if script.suffix != ".py":
    raise SystemExit("Select a Python (.py) file")

module_parts = list(relative_path.with_suffix("").parts)
if module_parts[-1] == "__init__":
    module_parts.pop()

if not module_parts:
    raise SystemExit("Cannot run the workspace root as a Python module")

sys.path.insert(0, str(workspace))
runpy.run_module(".".join(module_parts), run_name="__main__", alter_sys=True)
