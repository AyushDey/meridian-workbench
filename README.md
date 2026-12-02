# Meridian Case Intake Workbench

Which customer cases need attention today, and what is the evidence? This program reads a list of cases and short notes, applies one clear rule, and writes a report.

## Requirements

- Python 3.11 or newer
- Git

## Set up

macOS or Linux:

```
git clone https://github.com/AyushDey/meridian-workbench.git
cd meridian-workbench
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Windows PowerShell:

```
git clone https://github.com/<your-username>/meridian-workbench.git
cd meridian-workbench
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks the activation script, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once and try again.

## Run

```
python -m meridian_workbench
```

Expected output:

```
C-1002: OVERDUE_NOT_CLOSED (3 days)
C-1004: OVERDUE_NOT_CLOSED (2 days)
C-1005: OVERDUE_NOT_CLOSED (4 days)
C-1006: OVERDUE_NOT_CLOSED (2 days)
4 of 7 cases need attention
```

The full report is written to `outputs/attention_report.json`.

## Check

```
python tests/check_rules.py
python tests/check_ai_boundary.py
ruff check .
```

Success looks like "All rule checks passed", "AI boundary checks passed" and "All checks passed!".

## Settings

Settings live in `config/settings.toml`. To run for a different batch date without editing any file:

macOS or Linux: `MERIDIAN_BATCH_DATE=2025-03-13 python -m meridian_workbench`

Windows PowerShell: `$env:MERIDIAN_BATCH_DATE = "2025-03-13"` and then run the command above.

For local overrides, copy `.env.example` to `.env`. Never commit `.env`.

The AI mode is `recorded` by default. It reads saved responses from `fixtures/`, so no API key or internet is needed.

## Project layout

```
src/meridian_workbench/   the program, one job per module
tests/                    plain checks for the rules and the AI boundary
data/                     cases.csv and notes.json
config/                   settings.toml
fixtures/                 recorded model responses
outputs/                  generated report (not committed)
```
