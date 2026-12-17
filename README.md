# College Lab Reimbursement Checker

## Overview

A simple Python application developed during Week 1 of the TVRAN Tech Labs Engineering Internship to verify fictional student laboratory reimbursement claims.

## Features

- Validate reimbursement claims.
- Check receipt availability.
- Identify duplicate claim IDs.
- Validate reimbursement amounts.
- Display claim status.

## Technologies Used

- Python
- Git
- GitHub
- Visual Studio Code

## How to Run

```bash
git clone https://github.com/venkatesh09060444/Reimbursement_checker.git
cd Reimbursement_checker
python main.py
```

## Claim Checking Rules

| Scenario | Expected Result |
|---|---|
| Valid claim | READY FOR REVIEW |
| Missing receipt | RETURN TO STUDENT |
| Duplicate claim | DUPLICATE CLAIM |

## Testing

All three required claim scenarios were tested successfully.

An amount validation bug was identified and fixed. Manual testing after the fix was completed successfully.

## Bug Fix

The application previously accepted infinite reimbursement amounts. This was resolved using `math.isfinite()` to ensure that amounts are finite and positive.

## AI Assistance

ChatGPT was used for debugging guidance. The suggested fix was verified through manual testing.

## Scope

The application uses fictional claim data, plain-text input and output, and in-memory storage.

## Team Members

- Sahith
- Venkatesh
- Nani
- Jithu

## Project Status

Application development, bug fixing and manual testing are complete. The application is ready for demonstration and mentor review.
