# AI Usage Documentation

## Project
College Lab Reimbursement Checker

## Internship
Think Like a Product Builder – Week 1

## Team Members
- Sahith
- Venkatesh
- Nani
- Jithu

## 1. AI Tool Used

ChatGPT

## 2. Purpose of AI Usage

AI was used as a learning and development assistant to understand programming concepts, clarify doubts, identify potential bugs and improve project documentation.

## 3. Areas of AI Assistance

- Understanding project requirements.
- Learning Python concepts.
- Understanding conditional statements and loops.
- Improving input validation.
- Identifying potential bugs.
- Preparing test cases.
- Improving project documentation.

## 4. Specific AI-Assisted Improvement

**Problem:** The previous amount validation accepted positive infinity as a valid reimbursement amount.

**Question:** How can we prevent infinite values from being accepted as valid reimbursement amounts in Python?

**AI Suggestion:** Use `math.isfinite()` along with the positive amount condition.

**Previous Condition:**

`if amount > 0:`

**Improved Condition:**

`if math.isfinite(amount) and amount > 0:`

**Reason for Improvement:** Reimbursement amounts must be finite and greater than zero.

## 5. Verification of AI Suggestion

| Input | Expected Behavior |
|---|---|
| 500 | Accept |
| 0 | Reject |
| -500 | Reject |
| inf | Reject |
| abc | Reject |

Actual verification results are recorded in TEST_CASES.md.

## 6. Responsible AI Usage

- AI suggestions are treated as guidance rather than automatically accepted solutions.
- Team members are encouraged to understand the code before implementation.
- Suggested changes are verified through testing.
- Final implementation decisions remain the responsibility of the team.
- Real student information and confidential data should not be shared with AI tools.

## 7. Team Collaboration

The team discusses project requirements, shares knowledge, helps each other resolve doubts and uses AI assistance when additional clarification is needed.

## 8. Learning Outcomes

AI assistance supported the understanding of Python programming, input validation, exception handling, debugging, testing and technical documentation.

## 9. Conclusion

AI was used as a supporting tool for learning and product development. Understanding, implementation, testing and verification remain essential responsibilities of the team.