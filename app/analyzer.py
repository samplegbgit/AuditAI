def audit_report(data):

    print("\n--- Audit Report ---\n")

    total_amount = 0

    for txn_id, amount in data:

        amount = float(amount)

        total_amount += amount

        if amount > 50000:
            print(
                f"High Value Transaction: "
                f"{txn_id} (₹{amount})"
            )

    print("\nTotal Transaction Value: ₹", total_amount)

    average = total_amount / len(data)

    print("Average Transaction Value: ₹", round(average, 2))