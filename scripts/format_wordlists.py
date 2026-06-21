#!/usr/bin/env python3
# TelcoSec Academy - https://app.telcosec.net/

import os
import sys

HEADER = "# TelcoSec Academy - https://app.telcosec.net/\n"

def format_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    if not lines:
        return

    # Clean lines (remove trailing whitespace, remove CRLF)
    cleaned_lines = []
    
    for line in lines:
        clean_line = line.rstrip()
        if clean_line and clean_line != HEADER.strip() and not clean_line.startswith("# Generic") and not clean_line.startswith("# Nokia") and not clean_line.startswith("# Ericsson") and not clean_line.startswith("# Huawei") and not clean_line.startswith("# ZTE") and not clean_line.startswith("# Open5GS") and not clean_line.startswith("# Free5GC") and not clean_line.startswith("# OAI") and not clean_line.startswith("# srsRAN") and not clean_line.startswith("# Kamailio") and not clean_line.startswith("# Asterisk") and not clean_line.startswith("# Cisco") and not clean_line.startswith("# Mavenir") and not clean_line.startswith("# Radisys") and not clean_line.startswith("# ip.access") and not clean_line.startswith("# Parallel") and not clean_line.startswith("# Oracle"):
            # We want to preserve specific comments in core-network.txt, so let's adjust.
            # Actually, to make it safer for all wordlists:
            # We just preserve everything except the header, but remove duplicates.
            pass

    # A simpler approach that preserves all comments but removes duplicates of actual payloads
    preserved_comments = []
    payloads = []
    seen_payloads = set()
    
    for line in lines:
        clean_line = line.rstrip()
        if not clean_line:
            continue
            
        if clean_line == HEADER.strip():
            continue
            
        if clean_line.startswith("#"):
            preserved_comments.append(clean_line)
        else:
            if clean_line not in seen_payloads:
                payloads.append(clean_line)
                seen_payloads.add(clean_line)
                
    # To keep comment grouping intact (like in core-network.txt), deduplicating blindly might scramble order if we separate them.
    # Let's just do a simple pass: keep order, remove exact duplicates, remove trailing spaces.
    
    final_lines = []
    seen = set()
    
    for line in lines:
        clean_line = line.rstrip()
        if not clean_line:
            if not final_lines or final_lines[-1] != "":
                final_lines.append("")
            continue
            
        if clean_line == HEADER.strip():
            continue
            
        if clean_line.startswith("#"):
            final_lines.append(clean_line)
        else:
            if clean_line not in seen:
                final_lines.append(clean_line)
                seen.add(clean_line)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(HEADER)
        f.write("\n")
        for line in final_lines:
            f.write(line + "\n")

def main():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    count = 0
    
    for root, dirs, files in os.walk(root_dir):
        # Skip hidden directories like .github or .git
        if any(part.startswith('.') for part in root.split(os.sep)):
            continue
            
        for file in files:
            if file.endswith('.txt') and file != 'requirements.txt':
                filepath = os.path.join(root, file)
                format_file(filepath)
                count += 1
                
    print(f"Successfully formatted {count} wordlists.")

if __name__ == "__main__":
    main()
