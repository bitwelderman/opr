# Open Policy Repository (OPR) **UNSTABLE**

An open, machine-readable registry of policy statements — for AI, software, IoT, governance, and beyond.

- ✅ **Cryptographically verifiable** (each policy has a canonical hash)
- 🌍 **Multilingual by design** (no language is privileged)
- 🔗 **Composable** (policies can depend on, refine, or conflict with others)
- 🧪 **Testable** (includes example policies for CI/CD and prototyping)
- 🍴 **Fork-friendly** (create your own registry if needed)
- 🔧 **Build system included** (comprehensive build and validation tools)

---

## 💭 Motivation

The Open Policy Repository (OPR) addresses critical challenges in policy management across technical systems:

1. **AI Harm**: As AI systems become more powerful, they become increasingly difficult to control, making it essential to have a community-driven rule system.
2. **Complexity Problem**: As AI and dependent systems become increasingly complex, maintaining policy correctness becomes significantly more challenging.
3. **Fragmentation Problem**: Policies exist in silos across different platforms, making interoperability and consistency difficult to achieve.
4. **Verification Gap**: Lack of standardized, cryptographically-verifiable policy statements makes it hard to ensure policy integrity and authenticity.
5. **Governance Complexity**: Managing policies across different domains (AI, software, IoT, governance) requires a unified yet flexible approach.
6. **Trust and Neutrality**: Need for a decentralized, community-governed system that remains neutral while enabling verifiable policy adoption.

---


## 🎯 Goals

1. **Enable verifiable policy adoption** in technical systems.
2. **Democratize policy creation** through open contribution.
3. **Prevent harm** by rejecting policies that violate fundamental rights.
4. **Remain neutral** — we provide infrastructure, not dogma.

---

## 🧭 Guiding Principles

- **Universality**: Policies must respect internationally recognized human rights (UDHR, ICCPR).
- **Precision**: Avoid vague, poetic, or self-contradictory language.
- **Purpose**: Content must serve a technical, ethical, or regulatory function — not shock, harass, or promote hate.
- **Inclusivity**: No policy may exclude or degrade individuals or groups based on identity.

---

## 🚫 Rejection Policy

We **will reject** pull requests that include policies containing:

- **Hate speech** (racism, sexism, xenophobia, homophobia, etc.)
- **Non-consensual sexual content** (unless for medical/forensic purposes with clear scope)
- **Promotion of illegal acts** (e.g., violence, fraud, unauthorized surveillance)
- **Conspiracy theories or dehumanizing ideologies** (e.g., white supremacy, "red pill" extremism)

> ℹ️ **Note**: Context matters. A policy about *blocking* hate speech is welcome. A policy that *is* hate speech is not.

These policies are enforced by maintainers, with transparency in `policies/registry/moderation.yaml`.

---

## 🛠️ Build System

This repository includes a comprehensive build system:

```bash
# Run the complete build process
./build.sh

# Or run individual steps:
python3 scripts/validate.py validate    # Validate all policies
python3 scripts/validate.py update      # Update canonical hashes
python3 scripts/generate_hashes.py      # Generate hashes index
```

The build system:
- Validates all policies against schemas
- Updates canonical hashes
- Generates hash index for lookups
- Creates build manifest with metadata

---

## 🌟 Key Advantages

Using the Open Policy Repository provides several important benefits:

### 1. **Cryptographic Verification**
- Every policy has a canonical hash that can be verified independently
- Ensures policy integrity and prevents tampering
- Enables trust without central authority

### 2. **Multilingual Support**
- Policies available in multiple languages
- Preserves semantic meaning across translations
- Enables global accessibility

### 3. **Composability**
- Policies can build upon each other
- Supports complex rule hierarchies
- Enables modular policy design

### 4. **Technical Validation**
- Supports structured validation schemas:
  - **Data**: JSON Schema, XML Schema
  - **Code**: Semgrep rules, ESLint configs  
  - **Text**: Regex patterns + dictionaries
- Example validation rule:
  ```yaml
  validation_rule:
    type: regex
    pattern: "^[A-Z][a-z]*$"
    applies_to: "personal_name_field"
  ```

### 5. **Community Governance**
- Transparent moderation process
- Open contribution model
- Protection against bad actors

### 6. **Offline Operation**
- Policies can be cached and verified locally
- No internet connection required for validation
- Suitable for sensitive environments

---

## 🏢 Independence Disclaimer

The Open Policy Repository project operates independently without affiliation to any corporation, government, or special interest group. Read our full [Disclaimer](DISCLAIMER.md) for details about our commitment to neutrality and community governance.

---

## 💰 Support the Project

This project is maintained by volunteers. If you find it valuable, consider supporting us:

- Check our [FUNDING.yml](FUNDING.yml) file for current funding options
- Contributions help maintain infrastructure and development
- All funding goes directly to project maintenance

---

## 🤝 Contributing vs. Forking

### ✅ **First: contribute here!**
If your policy is **general-purpose**, **well-written**, and **aligned with human rights**, please submit a PR.

### 🍴 **Then: fork if needed**
If you represent a:
- Company with internal compliance rules,
- Community with specific cultural/legal norms,
- Research project with experimental governance,

→ **Fork this repo** and create your own registry.  
We encourage compatibility (same schema, hashes) so tools can interoperate.

---

## 🧪 Example Policies

See [`policies/examples/`](policies/examples/) for ready-to-use policies in tests and demos.

---

## 📚 Documentation

- [Architecture Overview](docs/architecture.md)
- [Integration Guide](docs/integration-guide.md)
- [Usage Scenarios](docs/usage-scenarios.md)
- [API Specification](integrations/spec/)

---

## 📜 License

Apache License 2.0 — see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
