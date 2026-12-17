# College Lab Reimbursement Checker

## Internship
Think Like a Product Builder

## Project Title
Build a Tiny College Lab Reimbursement Checker from Three Examples

## Team Members
- Sahith
- Venkatesh
- Nani
- Jithu

## 1. Project Overview

The College Lab Reimbursement Checker is a Python-based application designed to simplify the preliminary checking of student laboratory reimbursement claims. It identifies claims ready for faculty review, missing receipts, duplicate claims and invalid inputs.

## 2. Problem Statement

Manually checking reimbursement claims can be time-consuming and may lead to duplicate entries, missing information and inconsistent decisions. This application provides a simple and structured approach to preliminary claim validation.

## 3. Objectives

- Simplify reimbursement claim checking.
- Identify duplicate claims.
- Validate user inputs.
- Identify claims with missing receipts.
- Reduce manual checking errors.
- Support faculty decision-making.

## 4. Target Users

- Students submitting laboratory reimbursement claims.
- Faculty members reviewing reimbursement claims.

## 5. Input Requirements

| Input | Description |
|---|---|
| Claim ID | Unique identifier of the claim |
| Student ID | Identifier of the student |
| Amount | Finite positive reimbursement amount |
| Receipt | Receipt availability as yes or no |

## 6. Decision Rules

| Condition | Result |
|---|---|
| Previously accepted Claim ID | DUPLICATE CLAIM |
| Valid claim with receipt | READY FOR REVIEW |
| Claim without receipt | RETURN TO STUDENT |
| Unrecognized receipt input | INVALID RECEIPT INPUT |
| Empty Claim ID or Student ID | Request valid input |
| Invalid reimbursement amount | Request valid amount |

## 7. Core Features

- Multiple claim processing
- Claim ID and Student ID validation
- Amount validation
- Duplicate detection using sets
- Receipt availability checking
- Exception handling
- Case-insensitive input handling
- Structured claim results
- Final claim summary

## 8. Application Workflow

1. Enter the number of claims.
2. Collect claim details.
3. Validate user inputs.
4. Check for duplicate Claim IDs.
5. Evaluate receipt availability.
6. Display the claim result.
7. Generate the final claim summary.

## 9. Technologies Used

- Python 3
- Python math module
- Visual Studio Code
- Git
- GitHub
- Markdown

## 10. How to Run

1. Clone or download the repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Execute `python main.py`.
5. Enter the required claim details.
6. Review the individual results and final summary.

No external Python packages are required.

## 11. Sample Test Scenarios

| Claim ID | Student ID | Amount | Receipt | Expected Result |
|---|---|---|---|---|
| C101 | S101 | 500 | yes | READY FOR REVIEW |
| C102 | S102 | 300 | no | RETURN TO STUDENT |
| C101 | S101 | 500 | yes | DUPLICATE CLAIM |
| C103 | S103 | 200 | maybe | INVALID RECEIPT INPUT |

The duplicate scenario must be tested within the same program execution.

## 12. Expected Summary

- Total Claims: 4
- Ready for Review: 1
- Returned to Student: 1
- Duplicate Claims: 1
- Invalid Receipt Inputs: 1

## 13. Project Scope

The application performs preliminary claim checking and identifies claims that require faculty review or correction.

## 14. Limitations

- Duplicate detection is limited to the current program execution.
- Claim records are not permanently stored.
- Receipt availability is based on user input.
- Actual receipt documents are not verified.
- Final approval and reimbursement payments are outside the application scope.
- Previously returned claims can be corrected and resubmitted.

## 15. Project Documentation

- `main.py` – Application source code
- `README.md` – Project documentation
- `TEST_CASES.md` – Test scenarios and results
- `BUG_REPORT.md` – Identified bugs and improvements
- `AI_USAGE.md` – AI assistance and verification documentation
- `meeting_minutes/` – Daily team meeting records
- `WEEK_1_REPORT.md` – Weekly progress report

## 16. Future Enhancements

Subject to mentor guidance:

- Permanent claim storage
- Claim history
- Receipt document verification
- Faculty review interface
- Exportable claim reports

## 17. Conclusion

The College Lab Reimbursement Checker demonstrates how a real-world problem can be addressed through a simple Python application using structured decision rules, input validation, testing and collaborative development.