# CatPL: Companion Code and Data for *Communications at the Physical Layer*

This repository holds the runnable material for the textbook *Communications at the Physical Layer: Modulation, Coding, Access Technologies and Network Evolution Planning* by Keith Alan Rothschild (First Edition, 2027): every lab's code, the printed output each part should produce, Jupyter notebooks, the scripts that draw the book's figures, and (as they are released) datasets and known-answer test vectors. It lets readers run the labs without retyping code, and lets the material improve between printed editions.

## Quick start

**Linux or macOS** (Python 3.10–3.13):

```bash
git clone https://github.com/krothschild/CatPL && cd CatPL
bash setup/setup_linux_macos.sh
. .venv/bin/activate && python labs/lab05/part_a.py
```

**Windows 11** (PowerShell, Python 3.10–3.13 from python.org):

```powershell
git clone https://github.com/krothschild/CatPL; cd CatPL
powershell -ExecutionPolicy Bypass -File setup\setup_windows.ps1
.\.venv\Scripts\Activate.ps1; python labs\lab05\part_a.py
```

Each setup script creates a virtual environment, installs the requirements and runs every lab once, comparing the output with `labs/expected/`. It should end with `ALL LABS PASSED`.

## Labs by chapter

| Lab | Title | Chapter | Files | Extra |
|---|---|---|---|---|
| 1 | Decibels, Noise Floors and Link Budgets | 2 | README only (no code) |  |
| 2 | Line Coding and Baseline Wander | 3 | `part_a.py` |  |
| 3 | Building and Decoding Constellations | 5 | `part_a.py` |  |
| 4 | Bit Error Rate versus SNR | 5 | `part_a.py` |  |
| 5 | Interleaving Against Burst Errors | 6 | `part_a.py` |  |
| 6 | Timing and Carrier-Offset Recovery | 7 | `part_a.py` |  |
| 7 | An OFDM Link with Pilot-Based Channel Estimation | 9 | `part_a.py` |  |
| 8 | Simulating ALOHA and Capture | 10 | `part_a.py` |  |
| 9 | MIMO Capacity | 11 | `part_a.py` |  |
| 10 | A Payload Calculator | 12 | README only (no code) |  |
| 11 | Reading Impaired Constellations | 13 | `part_a.py`, `part_b.py`, `part_c.py` | PyPNM (optional extension A) |
| 12 | Classifying Impairments with Machine Learning | 13 | `part_a.py`, `part_b.py` | scikit-learn |
| 13 | Wi-Fi Site Survey | 18 | README only (no code) |  |
| 14 | Designing a PON | 19 | README only (no code) |  |
| 15 | FMCW Range–Doppler Processing | 23 | `part_a.py` |  |
| 16 | Coexistence Budgets and PON Transition Paths | 25 | `part_a.py`, `part_b.py` |  |
| 17 | Service-Group Capacity Planning | 26 | `part_a.py` |  |
| 18 | Planning a Spectrum Transition | 27 | `part_a.py`, `part_b.py` |  |
| 19 | A Trade Study under Uncertainty | 30 | `part_a.py` |  |

Run a part from its folder or from the repository root, for example `python labs/lab16/part_b.py`. A few parts reuse the code of an earlier part (Lab 4 uses Lab 3; Lab 12 Part B and Lab 18 Part B follow their Part A); `tools/run_labs.py` runs them together, as listed in `labs/manifest.json`. Notebook versions of every part are in `notebooks/`.

The code in `labs/` is generated from the book manuscript and must match the printed listings. To suggest a change to printed code, open an issue; the change is made in the manuscript and re-exported (see `CONTRIBUTING.md`).

## Optional tools

Some labs have optional extensions that use open-source DOCSIS tools by Maurice Garcia (PyPNM, MERLIN, RAVEN). They are installed separately, at the versions listed in `VERSIONS.md`; see `requirements-optional.md`.

## Errata

Corrections to the printed edition are listed in `ERRATA.md`. To report one, open an issue with the **Erratum** template.

## Citation

See `CITATION.cff`, or use GitHub's "Cite this repository" button.

## License

- **Code** (`labs/`, `tools/`, `setup/`, `figures/`, the code cells of `notebooks/`): Apache License 2.0 (`LICENSE`).
- **Datasets, documentation and notebook prose**: Creative Commons Attribution 4.0 International (`LICENSE-DATA-DOCS.md`), unless a dataset's own `LICENSE` says otherwise.
- **The book's text is not licensed by this repository**; it remains under the publisher's and author's copyright.
- Third-party material is listed in `NOTICE.md`.

## Acknowledgments

Maurice Garcia — DOCSIS Physical Layer and Proactive Network Maintenance (PNM) Subject Matter Expert and Open-Source Software Developer — suggested this repository, made his open-source tools and data available for use with the book, and suggested the diplexer group-delay exercise in Lab 11. His projects: [PyPNM](https://github.com/PyPNMApps/PyPNM), [MERLIN](https://github.com/mgarcia01752/merlin), [RAVEN](https://github.com/PyPNMApps/raven), [GroupDelay](https://github.com/mgarcia01752/GroupDelay) and [Q-Number-Format](https://github.com/mgarcia01752/Q-Number-Format).
