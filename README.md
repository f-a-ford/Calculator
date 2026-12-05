# Caluclator

A Python 3 calculator used from the Terminal, built step by step in SCCM4910.
Batch_Calculator is used from terminal, built to process files of calculations.

## What it will do
Add, subtract, multiply and divide two numbers; display the result.

Branch coursework aims:
- Process small files of calculations
- Complete a function which processes a calculation safely, delivered through repeatable checks, github actions and docker image
- Provide error codes when inputs cannot be accepted, such as ("Error", "", "DIVISION_BY_ZERO") when attempting to divide by 0, rather than crashing

## How to run it
Prerequisite: Python3
Test Dependency: pytest, SCCM4910 venv
Test activation: source /opt/python-venv/sccm-4910/bin/activate
		 ./check.sh
Hook Dependency: check.sh
Hook Activation: cp hooks/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
Expected test result: QUALITY GATE PASSED
Run: python3 batch_runner.py {file, provided: data/normal.csv and data/mixed.csv} {output file, eg: resutls.csv}
The program prints {Line number}, {OK/ERROR}, {result}, {Error code}
Note that if OK is printed, Error code will be blank; if Error is printed, result will be blank
