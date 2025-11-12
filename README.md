# SRE Python 20

A small collection of Python scripts used for the SRE log-parsing study.

This repository contains 20 example log-parsing programs and supporting artifacts used for learning, testing, and comparing parsing approaches.

## Contents

- `sre_log_parsing_20_programs.py` — main collection / runner for the example programs.
- `log_parsing_programs_summary.csv` — CSV summary of the programs and their characteristics.
- `SRE_Log_Parsing_Study_Guide.md` — companion study guide with notes and instructions.

## Requirements

- Python 3.8 or newer.
- No external packages are required by default (the examples use the Python standard library). If you add dependencies, include a `requirements.txt` file.

## Quick start

1. Create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate
```

2. Run the main script:

```powershell
python sre_log_parsing_20_programs.py
```

3. Inspect `log_parsing_programs_summary.csv` or open the study guide (`SRE_Log_Parsing_Study_Guide.md`) for more context.

## Contributing

If you add or modify programs, please:

- Update `log_parsing_programs_summary.csv` with a short description and any new metadata.
- Note changes in the study guide if they affect comparisons or methodology.

## Notes

- These examples are intended for educational use and experimentation. They demonstrate common parsing patterns and trade-offs rather than production-ready tooling.

## License

This repository does not include a license file. Add one if you intend to share or publish the code under a specific license.

---
If you'd like a different README tone (shorter, more technical, or with badges and CI instructions), tell me which style and I'll revise it.
