# COLLEGE LAB REIMBURSEMENT CHECKER

submitted_claim_ids = []

print("====================================")
print(" COLLEGE LAB REIMBURSEMENT CHECKER")
print("====================================")

number_of_claims = int(input("Enter number of claims: "))

for i in range(number_of_claims):

    print("\nEnter details for Claim", i + 1)

    claim_id = input("Enter Claim ID:")
    student_id = input("Enter Student ID:")
    amount = float(input("Enter Amount:"))
    receipt = input("Is receipt available? (yes/no):").strip().lower()

    print("\n----- CLAIM RESULT -----")

    if claim_id in submitted_claim_ids:
        print("Result: DUPLICATE CLAIM")

    else:
        submitted_claim_ids.append(claim_id)

        if amount <= 0:
            print("Result: INVALID AMOUNT")

        elif receipt == "no":
            print("Result: RETURN TO STUDENT")

        elif receipt == "yes":
            print("Result: READY FOR REVIEW")

        else:
            print("Result: INVALID RECEIPT INPUT")

    print("Claim ID:", claim_id)
    print("Student ID:", student_id)
    print("Amount: Rs.", amount)

print("\n====================================")
print("      CLAIM CHECKING COMPLETED")
print("====================================")