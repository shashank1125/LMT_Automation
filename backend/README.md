# WebOS Menu Automation Backend

This backend automates WebOS settings menu traversal for language translation QA, communicating with SoC via its IP address.

## Features
- Automated traversal and screenshot capture of all menu/submenu/popup UIs via the SoC.
- Uses an Excel file to dictate traversal tokens and regions, and to mark translation QA results ('OK', 'NG', 'NA') per region/language.
- Simultaneous traversal and Excel updating for speed.
- FastAPI endpoints for controlling the process and Excel file.

## Structure
- `app/`: Application code.
- `app/soc_automation/`: Code for automating SoC navigation, screenshots, and parsing menus.
- `app/excel_handler/`: Fast Excel loader and writer (openpyxl/pandas based).
- `app/core/`: Orchestrator, configuration, and globals.
- `requirements.txt`: Python dependencies.
- `tests/`: Testing utilities and mocks.

See individual modules for implementation details.
