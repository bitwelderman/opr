#!/bin/bash
# OPR Bootstrap Setup Script
# Sets up a basic OPR environment with recommended policies

set -e

echo "Open Policy Repository (OPR) Bootstrap Setup"
echo "============================================"

# Check if required tools are available
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is required but not installed."
    exit 1
fi

if ! command -v pip &> /dev/null; then
    echo "Error: pip is required but not installed."
    exit 1
fi

# Create necessary directories if they don't exist
mkdir -p policies/core policies/registry policies/examples

# Download baseline policies
echo "Downloading baseline policies..."
curl -sL https://raw.githubusercontent.com/bitwelderman/opr/main/bootstrap/policies.yaml -o bootstrap/policies.yaml

# Validate the downloaded policies
echo "Validating policies..."
python scripts/validate.py validate

# Generate hashes index
echo "Generating hashes index..."
python scripts/generate_hashes.py

# Verify hashes are correct
echo "Verifying hashes..."
python scripts/validate.py check

echo
echo "Bootstrap setup completed successfully!"
echo
echo "Next steps:"
echo "1. Review the policies in the policies/ directory"
echo "2. Customize policies for your specific needs"
echo "3. Run 'python scripts/validate.py validate' to verify any changes"
echo "4. Integrate with your application using the client libraries"
echo
echo "For more information, see:"
echo "- docs/integration-guide.md"
echo "- integrations/spec/README.md"
