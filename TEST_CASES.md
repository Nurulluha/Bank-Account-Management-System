# QA Test Cases — Bank Account Management System

| Test Case ID | Module | Test Scenario | Test Data | Expected Result | v1.0 (Initial) | v2.0 (Fixed) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TC_ACC_01** | Create Account | Create account with valid details | Acc: `1234`, Bal: `1000` | Account created; success message shown | Pass | Pass |
| **TC_ACC_02** | Create Account | Prevent duplicate account numbers | Acc: `1234` (existing) | Error: `"Account already exists."` | Pass | Pass |
| **TC_ACC_03** | Create Account | Reject negative initial balance | Acc: `5678`, Bal: `-500` | Validation error; account not created | **Fail (BUG_02)** | Pass |
| **TC_DEP_01** | Deposit | Deposit valid positive amount | Acc: `1234`, Amt: `500` | Balance increases to `$1500.00` | Pass | Pass |
| **TC_DEP_02** | Deposit | Reject zero or negative deposit | Acc: `1234`, Amt: `0` / `-50` | Validation error; balance unchanged | **Fail (BUG_05)** | Pass |
| **TC_WDR_01** | Withdraw | Withdraw amount within balance | Acc: `1234`, Amt: `300` | Balance decreases by `$300.00` | Pass | Pass |
| **TC_WDR_02** | Withdraw | Reject withdrawal exceeding balance | Acc: `1234`, Amt: `9999` | Error: `"Insufficient balance."` | Pass | Pass |
| **TC_BAL_01** | Check Balance | Check balance of existing account | Acc: `1234` | Displays accurate current balance | Pass | Pass |
| **TC_TRF_01** | Transfer | Transfer funds and return to main menu | From: `1234`, To: `8679`, Amt: `200` | Balances updated; menu redisplays | **Fail (BUG_01)** | Pass |
| **TC_TRF_02** | Transfer | Prevent self-account transfer | From: `1234`, To: `1234`, Amt: `100` | Validation error; transfer blocked | **Fail (BUG_05)** | Pass |
| **TC_TRF_03** | Transfer | Reject negative transfer amount | From: `1234`, To: `8679`, Amt: `-50` | Single clear invalid-amount message | **Fail (BUG_04)** | Pass |
| **TC_INP_01** | Input Validation | Enter non-numeric characters for amount | Amount: `"abc"` | Graceful error prompt without crashing | **Fail (BUG_03)** | Pass |
