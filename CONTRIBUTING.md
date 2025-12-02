# Contributing to Open Policy Repository (OPR)

Thank you for your interest in contributing to the Open Policy Repository! This document outlines the process for contributing policies, code, and documentation to the project.

## Code of Conduct

Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing.

## Ways to Contribute

### 1. Policy Contributions

We welcome new policy statements that align with our [guiding principles](README.md#guiding-principles). Before submitting a policy, please:

1. **Check existing policies** to avoid duplicates
2. **Follow our policy format** (YAML with language, text, and canonical_hash fields)
3. **Ensure your policy serves a technical, ethical, or regulatory purpose**
4. **Keep policies under 8192 characters, control codes, or symbols**
5. **Include translations** if possible (at least English is required)

### 2. Code Contributions

We welcome improvements to:
- Client libraries (JavaScript, Python, Rust)
- Validation scripts
- Documentation
- Test suites
- Examples

### 3. Documentation

Help improve our documentation by:
- Fixing typos or unclear language
- Adding examples
- Clarifying specifications
- Creating tutorials

## Getting Started

1. **Fork the repository**
2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/opr.git
   cd opr
   ```

3. **Create a new branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

4. **Make your changes**

5. **Test your changes**
   ```bash
   # Validate all policies
   python scripts/validate.py validate
   
   # Update hashes if you added/modified policies
   python scripts/validate.py update
   
   # Generate hash index
   python scripts/generate_hashes.py
   ```

6. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add your descriptive commit message"
   ```

7. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

8. **Open a pull request**

## Policy Contribution Guidelines

### 1. Policy Format

Each policy must be in YAML format with the following structure:

```yaml
language: en
text: |
  Your policy statement here.
  It should be clear, unambiguous, and purposeful.
canonical_hash: ""  # Leave empty, will be filled by maintainers
```

### 2. Translation Requirements

For multilingual support:
- Each translation should be in its own file (e.g., `en.yaml`, `pt.yaml`, `es.yaml`)
- All translations should express the same semantic meaning
- Include a `_meta.yaml` file to link translations together

### 3. Content Guidelines

- **Clear and precise**: Avoid vague or ambiguous language
- **Technical focus**: Content should serve a technical, ethical, or regulatory function
- **No hate speech**: Content must not promote hate, discrimination, or violence
- **Cultural sensitivity**: Be aware of cultural differences in interpretation
- **Legal compliance**: Policies should align with international human rights standards

### 4. Policy Categories

Organize policies in the appropriate directory:
- `policies/core/` - Fundamental policies applicable to all systems
- `policies/domain/` - Domain-specific policies (healthcare, finance, etc.)
- `policies/examples/` - Example policies for testing and demonstration
- `policies/registry/` - Policies governing the registry itself

## Development Workflow

### 1. Branch Naming

Use descriptive branch names:
- `feature/policy-name` - for new policies
- `bugfix/issue-description` - for bug fixes
- `docs/update-section` - for documentation updates
- `refactor/component-name` - for refactoring

### 2. Commit Messages

Write clear, descriptive commit messages:
- Use the imperative mood ("Add policy" not "Added policy")
- Be specific about what was changed
- Reference issues when applicable

### 3. Pull Request Requirements

All pull requests must:
- Pass validation checks (`python scripts/validate.py validate`)
- Include appropriate tests if adding new functionality
- Update documentation if applicable
- Follow the project's code style
- Include a clear description of the changes

## Testing

### 1. Policy Validation

Run the validation script to ensure all policies are properly formatted:
```bash
python scripts/validate.py validate
```

### 2. Hash Verification

Verify that all policy hashes are up to date:
```bash
python scripts/validate.py check
```

### 3. Update Hashes

After adding or modifying policies, update the canonical hashes:
```bash
python scripts/validate.py update
```

## Review Process

1. **Automated checks**: Pull requests are automatically validated against schema and size limits
2. **Community review**: Community members review policy content and technical correctness
3. **Maintainer approval**: Maintainers ensure the contribution aligns with project goals
4. **Merge**: Once approved, the pull request is merged

## Questions?

If you have questions about contributing, please:
- Check the existing issues and discussions
- Open a new issue for technical questions
- Contact the maintainers through the project's communication channels

## Recognition

We appreciate all contributions to the project. Contributors are acknowledged in our release notes and documentation.

Thank you for helping make the Open Policy Repository better for everyone!
