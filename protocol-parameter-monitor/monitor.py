import json
import argparse
import sys

def load_json(path):
    with open(path, 'r') as f:
        return json.load(f)

def check_params(prev_path, curr_path, config_path, epoch):
    prev = load_json(prev_path)
    curr = load_json(curr_path)
    config = load_json(config_path)
    
    network = config.get("network", "unknown")
    watched = config.get("watched_parameters", [])
    link_template = config.get("source_link_template", "")
    
    alerts = []
    
    for param in watched:
        old_val = prev.get(param)
        new_val = curr.get(param)
        
        if old_val is not None and new_val is not None:
            if old_val != new_val:
                link = link_template.format(epoch=epoch)
                alert = {
                    "network": network,
                    "parameter": param,
                    "previous_value": old_val,
                    "new_value": new_val,
                    "effective_epoch": epoch,
                    "source": link
                }
                alerts.append(alert)
    
    return alerts

def main():
    parser = argparse.ArgumentParser(description="Cardano Protocol Parameter Monitor")
    parser.add_argument("--prev", required=True, help="Path to previous epoch snapshot")
    parser.add_argument("--curr", required=True, help="Path to current epoch snapshot")
    parser.add_argument("--config", default="config.json", help="Path to config file")
    parser.add_argument("--epoch", required=True, type=int, help="The epoch where changes take effect")
    
    args = parser.parse_args()
    
    try:
        results = check_params(args.prev, args.curr, args.config, args.epoch)
        
        if not results:
            # Requirement: Produce no alerts for unchanged values or unwatched parameters
            sys.exit(0)
            
        for alert in results:
            print(f"[PROTOCOL PARAMETER ALERT]")
            print(f"Network: {alert['network']}")
            print(f"Parameter: {alert['parameter']}")
            print(f"Status: CHANGED")
            print(f"Previous Value: {alert['previous_value']}")
            print(f"New Value: {alert['new_value']}")
            print(f"Effective Epoch: {alert['effective_epoch']}")
            print(f"Record Link: {alert['source']}")
            print("-" * 30)
            
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
