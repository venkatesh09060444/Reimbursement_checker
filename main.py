
import math

print("======================================")
print("   COLLEGE LAB REIMBURSEMENT CHECKER")
print("======================================")

while True:
    try:
        n = int(input("Enter number of claims: "))

        if n > 0:
            break

        print("Please enter a positive number.")

    except ValueError:
        print("Invalid input. Enter a whole number.")

processed_claim_ids = set()

for i in range(n):

    # Input collection
    print(f"\nEnter details for Claim {i + 1}")

    claim_id = input("Enter Claim ID: ").strip().upper()
    student_id = input("Enter Student ID: ").strip().upper()

    # Amount validation
    while True:
        try:
            amount = float(input("Enter Amount: "))

            if math.isfinite(amount) and amount > 0:
                break

            print("Amount must be finite and greater than 0.")

        except ValueError:
            print("Invalid amount. Enter a numeric value.")

    receipt = input("Is receipt available? (yes/no): ").strip().lower()

    # Claim checking logic
    if claim_id in processed_claim_ids:
        result = "DUPLICATE CLAIM"

    elif receipt in ("yes", "y"):
        result = "READY FOR REVIEW"
        processed_claim_ids.add(claim_id)

    elif receipt in ("no", "n"):
        result = "RETURN TO STUDENT"

    else:
        result = "INVALID RECEIPT INPUT - REVIEW REQUIRED"

    # Result display logic
    print("\n----- CLAIM RESULT -----")
    print(f"Result: {result}")
    print(f"Claim ID: {claim_id}")
    print(f"Student ID: {student_id}")
    print(f"Amount: Rs. {amount:.2f}")

print("\n======================================")
print("       CLAIM CHECKING COMPLETED")
print("======================================")
