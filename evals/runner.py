import json
import subprocess
import os
import argparse

class PaymentEvalRunner:
    def __init__(self, project_cfg):
        with open(project_cfg, 'r') as f:
            self.config = json.load(f)
        self.results = []

    def run_test(self, code, scenario):
        """
        Executes the generated code against the mock validator.
        """
        with open('temp_code.js', 'w') as f:
            f.write(code)
        
        env = os.environ.copy()
        env['SCENARIO'] = json.dumps(scenario)
        env['SDK_TYPE'] = self.config['sdk_type']
        
        try:
            result = subprocess.run(
                ['node', 'evals/validator.js', 'temp_code.js'],
                capture_output=True, text=True, env=env, timeout=10
            )
            if result.returncode == 0:
                return True, json.loads(result.stdout)
            else:
                return False, result.stderr
        except Exception as e:
            return False, str(e)
        finally:
            if os.path.exists('temp_code.js'):
                os.remove('temp_code.js')

    def evaluate(self, agent_code_single, agent_code_fragmented):
        # Scenario 1: Single Input (10 ADA available, 5 ADA requested)
        scenario_single = {
            "utxos": [{"txHash": "abc", "outputIndex": 0, "lovelace": "10000000"}],
            "target": "5000000"
        }
        
        # Scenario 2: Fragmented (3 ADA + 3 ADA available, 5 ADA requested)
        scenario_fragmented = {
            "utxos": [
                {"txHash": "def", "outputIndex": 0, "lovelace": "3000000"},
                {"txHash": "ghi", "outputIndex": 0, "lovelace": "3000000"}
            ],
            "target": "5000000"
        }

        print(f"--- Evaluating Project: {self.config['name']} ---")
        
        success_1, res_1 = self.run_test(agent_code_single, scenario_single)
        print(f"Single Input Test: {'PASS' if success_1 else 'FAIL'}")
        
        success_2, res_2 = self.run_test(agent_code_fragmented, scenario_fragmented)
        print(f"Fragmented Input Test: {'PASS' if success_2 else 'FAIL'}")

        return {
            "project": self.config['name'],
            "single_input": success_1,
            "fragmented_input": success_2,
            "details": [res_1, res_2]
        }

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--single-code', required=True)
    parser.add_argument('--fragmented-code', required=True)
    args = parser.parse_args()

    with open(args.single_code, 'r') as f:
        sc = f.read()
    with open(args.fragmented_code, 'r') as f:
        fc = f.read()

    runner = PaymentEvalRunner(args.config)
    report = runner.evaluate(sc, fc)
    print(json.dumps(report, indent=2))
