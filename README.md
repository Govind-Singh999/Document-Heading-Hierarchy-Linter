# Document Heading Hierarchy Linter

**GOVIND AI LABS — Govind Singh Kushwah**

Audit document heading levels for skipped hierarchy levels and multiple top-level headings.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Checks explicit heading levels in supplied fictional documents; no PDF parsing or accessibility certification.

## Research Context and Attribution

- [docling-project/docling](https://github.com/docling-project/docling) — previously reported license metadata: MIT; research reference only.
- [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured) — previously reported license metadata: Apache-2.0; research reference only.

Independently written with AI assistance. No upstream code, datasets, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
