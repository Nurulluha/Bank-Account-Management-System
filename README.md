
# Bank Account Management System — QA Testing & Code Refactoring

## Project Overview
A Python CLI banking application originally developed by me as a Software Engineering mini-project at The Open University of Sri Lanka (EEI3372) and subsequently audited using **White-Box and Functional QA Testing** to identify, document, and resolve edge-case defects.

## QA Scope & Methodology
- **Test Types:** Functional Testing, Boundary Value Analysis (BVA), Negative Testing, and Regression Testing.
- **Documentation:** Structured Test Case Suite (`TEST_CASES.md`) and Defect Log.

## Defects Identified & Resolved (v1.0 -> v2.0)
| Bug ID | Severity | Defect Summary | Resolution |
| :--- | :--- | :--- | :--- |
| **BUG_01** | High | Stray `break` statement exited the application immediately after executing a fund transfer | Removed premature `break` and added dedicated Option `6. Exit` |
| **BUG_02** | High | `create_account()` permitted negative initial balances | Added `initial_balance < 0` validation guard |
| **BUG_03** | Medium | Unhandled `ValueError` crash when entering non-numeric text for amounts | Added `get_float_input()` wrapper with `try-except ValueError` handling |
| **BUG_04** | Low | Negative transfer amounts triggered duplicate/misleading `"Insufficient balance"` output | Refactored `transfer()` validation flow to display a single accurate error |
| **BUG_05** | Low | `$0` transactions and self-account transfers were permitted | Updated amount checks to `> 0` and blocked `sender == recipient` transfers |

## How to Run
```bash
python bank_account_management.py
