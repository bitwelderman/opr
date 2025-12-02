#!/usr/bin/env python3
"""
OPR Hash Generator

Generates the hashes index file for all policies.
"""

import os
import yaml
import hashlib
from pathlib import Path

def calculate_hash(text: str) -> str:
    """Calculate SHA-256 hash of text (UTF-8 encoded)."""
    return hashlib.sha256(text.strip().encode('utf-8')).hexdigest()

def find_policy_files(root_dir: str) -> list:
    """Find all policy files in the directory tree."""
    policy_files = []
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.yaml') and file != '_meta.yaml':
                policy_files.append(os.path.join(root, file))
    return policy_files

def generate_hashes_index(policies_dir: str, output_file: str):
    """Generate hashes index file."""
    policy_files = find_policy_files(policies_dir)
    hashes = {}
    
    for policy_path in policy_files:
        with open(policy_path, 'r', encoding='utf-8') as f:
            policy = yaml.safe_load(f)
        
        # Calculate hash from the policy field
        hash_val = calculate_hash(policy['policy'])
        # Store relative path from policies directory
        rel_path = os.path.relpath(policy_path, policies_dir)
        hashes[hash_val] = rel_path
    
    # Write hashes to output file
    with open(output_file, 'w', encoding='utf-8') as f:
        yaml.dump(hashes, f, default_flow_style=False)

def main():
    """Main function."""
    policies_dir = "policies"
    output_file = "hashes/index.yaml"
    
    generate_hashes_index(policies_dir, output_file)
    print(f"Hashes index generated at {output_file}")

if __name__ == "__main__":
    main()
