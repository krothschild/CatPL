# Datasets

Each dataset lives in its own folder with:

- `README.md`: provenance, collection method, labels and units;
- `LICENSE`: CC BY 4.0 by default (MIT for M. Garcia's MoCA data, keeping "Copyright (c) 2017 Maurice Garcia");
- a statement that the data is anonymized and how (for PyPNM captures, its sanitization utility, plus removal of serial numbers, IP addresses, host names and node identifiers, with timestamps made relative);
- a JSON sidecar describing each data file (label, impairment parameters, channel parameters).

Synthetic data is labeled `synthetic` in its folder name and README.

Planned: `pnm-labeled/`, a labeled, anonymized set of PNM captures (RxMER, channel estimates, FEC summaries, pre-equalization) for Lab 12 Part C, or a clearly labeled synthetic equivalent generated with the Lab 11 Part C1 and C2 models.
