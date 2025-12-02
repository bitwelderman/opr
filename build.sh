#!/bin/bash
# OPR Build Script
# Sets up the Open Policy Repository, validates policies, and generates hashes

set -e

echo "Open Policy Repository (OPR) Build System"
echo "========================================="

# Check if required tools are available
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is required but not installed."
    exit 1
fi

if ! command -v pip &> /dev/null; then
    echo "Error: pip is required but not installed."
    exit 1
fi

echo "Step 1: Installing required Python packages..."
pip install jsonschema pyyaml || echo "Note: If installation fails, install manually with 'pip install jsonschema pyyaml'"

echo "Step 2: Validating all policies..."
python3 scripts/validate.py validate

echo "Step 3: Clearing canonical hashes (preparing for regeneration)..."
# Temporarily clear all canonical_hash values to prepare for regeneration
python3 -c "
import os
import yaml
from pathlib import Path

def clear_canonical_hashes():
    for root, dirs, files in os.walk('policies'):
        for file in files:
            if file.endswith('.yaml') and file != '_meta.yaml':
                filepath = os.path.join(root, file)
                with open(filepath, 'r', encoding='utf-8') as f:
                    policy = yaml.safe_load(f)
                
                if policy is not None and 'canonical_hash' in policy:
                    policy['canonical_hash'] = ''
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    yaml.dump(policy, f, default_flow_style=False, allow_unicode=True)

clear_canonical_hashes()
"

echo "Step 4: Updating canonical hashes..."
python3 scripts/validate.py update

echo "Step 5: Generating hashes index..."
python3 scripts/generate_hashes.py

echo "Step 6: Final validation..."
python3 scripts/validate.py validate

echo "Step 7: Creating build manifest..."
cat > build/manifest.json << EOF
{
  "build_timestamp": "$(date -Iseconds)",
  "policy_count": $(find policies -name "*.yaml" -not -name "_meta.yaml" | wc -l),
  "hash_index_size": $(stat -c%s hashes/index.yaml 2>/dev/null || echo 0),
  "registry_config": "$(cat registry-config.yaml | python3 -c 'import sys, yaml; print(yaml.safe_load(sys.stdin)["registry"]["version"])')"
}
EOF

echo
echo "Build completed successfully!"
echo "Build manifest created at build/manifest.json"
echo
echo "Next steps:"
echo "1. Review the updated policies with canonical hashes"
echo "2. Verify the hashes/index.yaml file"
echo "3. Run 'python3 scripts/validate.py check' to verify hash consistency"
echo
echo "For integration, see docs/integration-guide.md"
