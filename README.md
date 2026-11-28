# Face Privacy Toolkit

Local differential privacy and redaction helpers for face embeddings and metadata.

Part of the **Vision Labs** collection: small, auditable, local-first computer-vision tools.

## Consent, privacy and scope

This project is **local-first** and designed for images you are allowed to process.
It does not scrape the web, identify strangers, or upload data anywhere.

- Use only with informed, revocable consent from every subject.
- Keep embeddings and metadata on hardware you control.
- Run `face-bias-audit` before using any threshold on real people.
- Do not use this project for covert surveillance, law-enforcement targeting,
  or decisions that affect a person's rights, safety, or access to services.

## Install

```bash
pip install -e ".[test]"
```

## Quick start

```python
from face_privacy_toolkit.privacy import add_noise, pseudonymize

noisy = add_noise(embedding, epsilon=0.8, seed=42)
alias = pseudonymize("alice", my_local_secret)
```

Differential privacy reduces but does not eliminate re-identification risk.
Choose epsilon with a privacy budget you can defend, and keep the key local.

## Test

```bash
pytest -q
```

## License

MIT — see [LICENSE](LICENSE).
