# due_amount.py
# A tiny one-file program to compute due amount after payment

def main():
    print("Due Amount Calculator (single file)")
    try:
        bill = float(input("Enter bill amount: ").strip())
        payment = float(input("Enter payment amount: ").strip())
    except ValueError:
        print("Error: please enter numeric values.")
        return

    if bill < 0 or payment < 0:
        print("Error: amounts must be non-negative.")
        return

    due = bill - payment

    # Basic rules
    if due > 0:
        status = "Outstanding"
    elif due < 0:
        status = "Overpaid"
    else:
        status = "Paid in full"

    print(f"\nBill amount: {bill:.2f}")
    print(f"Payment    : {payment:.2f}")
    print(f"Due amount : {due:.2f}  -> {status}")

if __name__ == "__main__":
    main()
