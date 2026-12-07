$ErrorActionPreference = "Stop"
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python tools\run_labs.py
Write-Host "Done. Activate later with: .\.venv\Scripts\Activate.ps1"
