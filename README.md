# College Lab Reimbursement Checker

## Project Overview

The College Lab Reimbursement Checker is a Python-based command-line application developed as part of Week 1 of the TVRAN Tech Labs Engineering Internship.

The application helps validate student reimbursement claims for college laboratory components by checking receipt availability, amount validity and duplicate claim IDs.

## Problem Statement

Students submit reimbursement claims for laboratory expenses. Faculty reviewers need to identify valid claims, missing receipts and duplicate submissions before processing reimbursements.

This project provides a simple solution to perform these initial checks.

## Objectives

- Simplify the initial reimbursement verification process.
- Identify claims with missing receipts.
- Detect duplicate claim submissions.
- Validate reimbursement amounts.
- Reduce manual verification errors.

## Features

- Accepts multiple reimbursement claims.
- Collects claim ID, student ID, amount and receipt availability.
- Detects duplicate claim IDs previously marked ready for review.
- Validates positive and finite reimbursement amounts.
- Handles invalid numeric inputs.
- Displays individual claim results.
- Uses in-memory data storage.

## Technologies Used

- Python 3
- Python Math Module
- Git
- GitHub
- Visual Studio Code

## Project Structure

```text
Reimbursement_checker/
├── main.py
└── README.md
```

## Installation and Execution

### Prerequisites

- Python 3
- Git

### Clone the Repository

```bash
git clone https://github.com/venkatesh09060444/Reimbursement_checker.git
```

### Navigate to the Project Folder

```bash
cd Reimbursement_checker
```

### Run the Application

```bash
python main.py
```

For Windows, the following command can also be used:

```powershell
py main.py
```

No additional Python packages are required.

## Application Workflow

1. Enter the number of reimbursement claims.
2. Enter the claim ID.
3. Enter the student ID.
4. Enter the reimbursement amount.
5. Specify whether a receipt is available.
6. Validate the claim using the defined rules.
7. Display the claim result.

## Claim Validation Rules

| Condition | Result |
|---|---|
| Valid claim with receipt | READY FOR REVIEW |
| Missing receipt | RETURN TO STUDENT |
| Previously accepted claim ID | DUPLICATE CLAIM |
| Invalid receipt input | REVIEW REQUIRED |
| Invalid reimbursement amount | Request a valid amount |

## Sample Test Cases

| Claim ID | Student ID | Amount | Receipt | Expected Result |
|---|---|---:|---|---|
| C101 | S101 | 500 | Yes | READY FOR REVIEW |
| C102 | S102 | 300 | No | RETURN TO STUDENT |
| C101 | S101 | 500 | Yes | DUPLICATE CLAIM |

The duplicate claim example must be tested within the same application execution.

## Sample Output

```text
======================================
   COLLEGE LAB REIMBURSEMENT CHECKER
======================================

Enter number of claims: 1

Enter details for Claim 1
Enter Claim ID: C101
Enter Student ID: S101
Enter Amount: 500
Is receipt available? (yes/no): yes

----- CLAIM RESULT -----
Result: READY FOR REVIEW
Claim ID: C101
Student ID: S101
Amount: Rs. 500.00

======================================
       CLAIM CHECKING COMPLETED
======================================
```

## Testing and Bug Fix

Seven manual test cases were executed against the initial application.

| Test Case | Before Fix |
|---|---|
| Valid claim | PASS |
| Missing receipt | PASS |
| Duplicate claim | PASS |
| Negative amount | PASS |
| Zero amount | PASS |
| Non-numeric amount | PASS |
| Infinite amount | FAIL |

### Bug Identified

The initial application accepted infinite reimbursement amounts because the validation condition only checked whether the amount was greater than zero.

### Solution

The math.isfinite() method was introduced to ensure that reimbursement amounts are finite and positive.

```python
if math.isfinite(amount) and amount > 0:
```

The bug fix was submitted through the day4-bug-fix branch. Full regression testing and mentor review are pending confirmation.

## Current Limitations

- Data is stored temporarily during program execution.
- No permanent database storage.
- No graphical user interface.
- No authentication or authorization.
- No actual receipt file uploads.
- No automatic reimbursement approval or payment processing.

## Future Enhancements

- Web-based application using FastAPI.
- PostgreSQL database integration.
- Student and faculty dashboards.
- Authentication and role-based authorization.
- Permanent claim records.
- Improved testing and modular code structure.

## AI Assistance

ChatGPT was used for Python learning, debugging guidance, amount validation improvements and documentation preparation.

The initial bug was reproduced through manual testing. AI-generated suggestions require independent verification before acceptance.

## Team Members

- Sahith
- Venkatesh
- Nani
- Jithu

## Internship Details

**Organization:** TVRAN Tech Labs

**Program:** Engineering Internship

**Week:** 1

**Theme:** Think Like a Product Builder

**Project:** College Lab Reimbursement Checker

## Project Status

The basic reimbursement checker has been implemented. Final testing, individual assessment and mentor review are pending confirmation.

This project uses fictional claim data and is intended for educational purposes only.
