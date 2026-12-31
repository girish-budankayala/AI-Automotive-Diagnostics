# AI Automotive Diagnostics – Prototype

A beginner-friendly, rule-based automotive diagnostic prototype built with Python.
The prototype accepts a Diagnostic Trouble Code (DTC), looks it up in a local JSON
knowledge base, and displays its description, possible causes, and suggested
inspection steps.

## Current scope

- Intended as an initial software prototype for passenger cars and cargo vans.
- Supports the following example DTC entries:
  - `P0300` – Random or Multiple Cylinder Misfire Detected
  - `P0301` – Cylinder 1 Misfire Detected
  - `P0171` – System Too Lean – Bank 1
- Provides a menu to diagnose a code, list supported codes, or exit.
- Handles unknown DTC entries and reports missing or invalid database files.

## Project structure

```text
AI_Automotive_Diagnostics_Prototype/
├── backend/
│   └── diagnostics.py
├── data/
│   └── diagnostic_codes.json
├── .gitignore
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.10 or newer
- No third-party Python packages are required.

## Run locally

Open a terminal in the project root directory and run:

```powershell
python backend/diagnostics.py
```

Then select an option from the menu. For example, choose `1` and enter `P0301`.

## Example

```text
==========================================
       AI AUTOMOTIVE DIAGNOSTICS
==========================================
1. Diagnose Vehicle Fault
2. View Supported DTC Codes
3. Exit
==========================================
Enter your choice: 1
Enter Vehicle DTC Code: P0301
```

The program then displays the code description, possible causes, and recommended
inspection steps from the JSON database.

## Important limitations and safety

This is an educational software prototype. It does not connect to a vehicle,
read live sensor data, communicate with an ECU, or perform an actual vehicle
inspection. The database contains a small set of illustrative generic DTC
entries and is not a substitute for manufacturer-specific service information.

A DTC identifies a detected condition; it does not necessarily identify the
component that has failed. Confirm any diagnosis using the vehicle's service
manual, suitable diagnostic equipment, and qualified inspection. Do not use
this prototype to make safety-critical repair or driving decisions.

## Planned improvements

- Expand and validate the DTC knowledge base.
- Add vehicle make, model, year, engine, and market selection.
- Add automated tests and structured diagnostic reports.
- Build a web dashboard.
- Explore read-only OBD-II data integration.
- Add a Generative AI explanation layer with verified source information.

## License

Choose a license before publishing or reusing this project. If you want others
to freely use, modify, and distribute it, consider adding an appropriate
open-source license file.
