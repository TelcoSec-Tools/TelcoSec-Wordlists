#!/usr/bin/env python3
# TelcoSec Academy - https://app.telcosec.net/

import argparse
import sys

def parse_zam(zam_str):
    parts = zam_str.split('-')
    if len(parts) != 3:
        raise ValueError("Z-A-M must be in format Z-A-M (e.g., 2-034-1)")
    z = int(parts[0])
    a = int(parts[1])
    m = int(parts[2])
    if z < 0 or z > 7 or a < 0 or a > 255 or m < 0 or m > 7:
        raise ValueError("Invalid ITU Z-A-M range. Z:0-7, A:0-255, M:0-7")
    return (z << 11) | (a << 3) | m

def to_zam(pc):
    if pc < 0 or pc > 16383:
        raise ValueError("ITU Point Code out of range (0-16383)")
    z = (pc >> 11) & 0x7
    a = (pc >> 3) & 0xFF
    m = pc & 0x7
    return f"{z}-{a:03d}-{m}"

def main():
    parser = argparse.ArgumentParser(
        description="TelcoSec SS7 Point Code Generator & Converter."
    )
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--decimal", type=int, help="SS7 Point code in decimal format")
    group.add_argument("--hex", type=str, help="SS7 Point code in hexadecimal format")
    group.add_argument("--zam", type=str, help="SS7 Point code in ITU Zone-Area-Member format (e.g. 2-034-1)")
    group.add_argument("--generate", action="store_true", help="Generate all ITU point codes and write to output")

    parser.add_argument("--output", type=str, help="Output file when using --generate")

    args = parser.parse_args()

    if args.generate:
        if not args.output:
            print("Error: --output is required when using --generate")
            sys.exit(1)
            
        print(f"Generating all valid ITU Point Codes to {args.output}...")
        with open(args.output, "w") as f:
            f.write("# TelcoSec Academy - https://app.telcosec.net/\n\n")
            for pc in range(16384):
                z_a_m = to_zam(pc)
                f.write(f"{pc},{hex(pc)},{z_a_m}\n")
        print("Done.")
        sys.exit(0)

    try:
        pc = None
        if args.decimal is not None:
            pc = args.decimal
        elif args.hex:
            pc = int(args.hex, 16)
        elif args.zam:
            pc = parse_zam(args.zam)

        if pc is not None:
            print(f"--- SS7 Point Code Conversion ---")
            print(f"Decimal : {pc}")
            print(f"Hex     : {hex(pc)}")
            if 0 <= pc <= 16383:
                print(f"ITU Z-A-M: {to_zam(pc)}")
            else:
                print("ITU Z-A-M: Out of ITU 14-bit range")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
