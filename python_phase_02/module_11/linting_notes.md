# Linting Notes

## Tool Used
Ruff

## Modules Checked
Module 01 to Module 06

## Before Linting
Found 2 errors, out of which 1 was automatically fixable.

## Issues Fixed

### 1. F841 - Unused Variable
File: module_04/retry_08.py

The exception variable `e` was declared but never used.
Updated the print statement to include the exception message
so that the reason for each failed attempt is displayed.

Before: `print(f" Attempt {attempt} failed")`

After: `print(f" Attempt {attempt} failed with {e}")`

### 2. E721 - Type Comparison
File: module_06/config_loader.py

Used `!=` to compare data types.
Replaced it with `is not` for exact type comparison.

Before: `if type(config[key]) != expected_type:`

After: `if type(config[key]) is not expected_type:`

## After Linting
All checks passed!

## Summary
- Total issues found: 2
- Total issues fixed: 2
- Remaining issues: 0