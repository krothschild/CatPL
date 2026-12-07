# Contributing

Thank you for helping improve the companion material.

## What goes where

- **Printed code changes only through the manuscript.** The files in `labs/` are generated from the book by the author's export script. If you find a bug in a lab, open an issue (the **Lab problem** template); a fix is made in the manuscript, re-exported, and listed in `ERRATA.md` if it affects the printed edition.
- **Unprinted material** (notebooks, extra exercises, datasets, test vectors) can be proposed by pull request.
- **Errata** in the book's text: open an issue with the **Erratum** template, giving the page, section and correction.

## Rules for every pull request

1. Run `python tools/run_labs.py`; it must print `ALL LABS PASSED`.
2. Run `python tools/check_repo.py`; it must pass. Install it as a pre-commit hook:
   ```bash
   printf '#!/bin/sh\npython tools/check_repo.py\n' > .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
   ```
3. Never commit correspondence, review material, unreleased third-party results, specification text from standards bodies, secrets (SNMP communities, passwords, tokens), or real IP or MAC addresses. Use documentation addresses (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24) and the placeholder MAC `aa:bb:cc:dd:ee:ff`.
4. Datasets need a README (provenance, collection method, labels), a LICENSE, a statement of how they were anonymized, and JSON sidecars describing each file. Synthetic data must say so in its folder name and README.
5. Keep examples generic: use the book's fictional operator, Metro Cable, and name no operators, vendors or employers.
6. Use American spelling.

All contributors follow the `CODE_OF_CONDUCT.md`.
