import os
import subprocess
import json
import argparse
from typing import Dict, List

class EvalRunner:
    def __init__(self, project_dir: str):
        self.project_dir = project_dir
        self.config = self._load_config()

    def _load_config(self):
        with open(os.path.join(self.project_dir, "project.json"), "r") as f:
            return json.load(f)

    def run_test(self, patch_path: str = None) -> Dict:
        """
        Applies a patch (if provided), runs the toolchain's test suite, and returns results.
        """
        if patch_path:
            self._apply_patch(patch_path)
        
        cmd = self.config["test_command"]
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=self.project_dir)
        
        # Parse output based on toolchain
        success = result.returncode == 0
        return {
            "project": self.config["name"],
            "success": success,
            "output": result.stdout,
            "error": result.stderr
        }

    def _apply_patch(self, patch_path: str):
        target_file = os.path.join(self.project_dir, self.config["main_validator"])
        with open(patch_path, "r") as f:
            content = f.read()
        with open(target_file, "w") as f:
            f.write(content)

def main():
    parser = argparse.ArgumentParser(description="Validator Toolchain Eval Runner")
    parser.add_argument("--project", required=True, choices=["aiken", "opshin"])
    parser.add_argument("--patch", help="Path to the agent's generated validator file")
    args = parser.parse_args()

    project_path = f"projects/{args.project}"
    runner = EvalRunner(project_path)
    report = runner.run_test(args.patch)
    
    print(f"--- Results for {report['project']} ---")
    print(f"Status: {'PASSED' if report['success'] else 'FAILED'}")
    if not report['success']:
        print(f"Error:\n{report['error']}")
        print(f"Output:\n{report['output']}")

if __name__ == "__main__":
    main()
