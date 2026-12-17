# Bug Report and Code Improvements

## Project
College Lab Reimbursement Checker

## Internship
Think Like a Product Builder – Week 1

## Team Members
- Sahith
- Venkatesh
- Nani
- Jithu

## Objective
To identify, reproduce and resolve issues in the reimbursement checker and improve its reliability.

## Bug 1: Empty Claim ID

**Issue:** The previous code accepted empty Claim IDs.

**Steps to Reproduce:** Press Enter without providing a Claim ID.

**Expected Behavior:** The program should reject empty Claim IDs.

**Previous Behavior:** The program accepted an empty Claim ID.

**Fix:** Added a while loop to validate the Claim ID.

**Expected Behavior After Fix:** The program displays "Claim ID cannot be empty" and requests a valid ID.

## Bug 2: Empty Student ID

**Issue:** The previous code accepted empty Student IDs.

**Steps to Reproduce:** Press Enter without providing a Student ID.

**Expected Behavior:** The program should reject empty Student IDs.

**Previous Behavior:** The program accepted an empty Student ID.

**Fix:** Added Student ID validation using a while loop.

**Expected Behavior After Fix:** The program requests a valid Student ID.

## Bug 3: Infinite Amount

**Issue:** The previous amount validation could accept positive infinity.

**Steps to Reproduce:** Enter `inf` as the reimbursement amount.

**Expected Behavior:** Only finite positive amounts should be accepted.

**Previous Behavior:** Positive infinity satisfied the positive amount condition.

**Fix:** Used `math.isfinite()` along with positive amount validation.

**Expected Behavior After Fix:** The program rejects infinite amounts and requests a valid amount.

## Additional Product Improvements

- Changed APPROVED to READY FOR REVIEW because final approval belongs to faculty.
- Separated claim checking logic from result display logic.
- Added a final claim processing summary.
- Improved output formatting and error messages.

## Verification

| Bug ID | Issue | Fix Implemented | Test Status |
|---|---|---|---|
| BUG01 | Empty Claim ID | Yes | |
| BUG02 | Empty Student ID | Yes | |
| BUG03 | Infinite amount | Yes | |

## Testing Evidence

Refer to TEST_CASES.md and the corresponding terminal screenshots.

## Conclusion

The identified issues were addressed through input validation and code improvements. Final verification is based on the recorded test results.