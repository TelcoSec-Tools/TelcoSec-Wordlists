#!/usr/bin/env python3
# TelcoSec Academy - https://app.telcosec.net/

import sys
import argparse
import re

def extract_endpoints_from_yaml(file_path):
    endpoints = set()
    in_paths_section = False
    
    # Simple regex to capture paths in OpenAPI
    # Example:
    # paths:
    #   /namf-comm/v1/ue-contexts:
    #     get: ...
    path_regex = re.compile(r"^\s+((?:/[a-zA-Z0-9\-\.\_~]+)+[/{a-zA-Z0-9\-\.\_~}]*):?")
    
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("paths:"):
                    in_paths_section = True
                    continue
                elif in_paths_section and line and not line.startswith(" ") and not line.startswith("\n"):
                    # Exited the paths section
                    in_paths_section = False
                
                if in_paths_section:
                    match = path_regex.search(line)
                    if match:
                        endpoints.add(match.group(1))
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return []
        
    return sorted(list(endpoints))

def main():
    parser = argparse.ArgumentParser(
        description="TelcoSec OpenAPI Endpoint Extractor - Extract REST API paths from 3GPP YAML specs."
    )
    
    parser.add_argument("--spec", required=True, help="Path to the OpenAPI YAML specification file")
    parser.add_argument("--output", help="Output file to append extracted endpoints (default: stdout)")
    
    args = parser.parse_args()
    
    endpoints = extract_endpoints_from_yaml(args.spec)
    
    if not endpoints:
        print(f"No endpoints found in {args.spec}")
        sys.exit(1)
        
    if args.output:
        try:
            with open(args.output, "a", encoding="utf-8") as f:
                f.write(f"\n# Extracted from {args.spec}\n")
                for ep in endpoints:
                    f.write(ep + "\n")
            print(f"Successfully appended {len(endpoints)} endpoints to {args.output}")
        except Exception as e:
            print(f"Error writing to {args.output}: {e}")
    else:
        print(f"# Extracted from {args.spec}")
        for ep in endpoints:
            print(ep)

if __name__ == "__main__":
    main()
