    
    

"""ATM withdrawal simulation - Programming for Data Science (TP Group Activity)"""

# ---------- Default variables ----------
balance = 2490
machine = {100: 50, 50: 20, 20: 300, 10: 0, 5: 200, 1: 10}
MAX_WITHDRAW = 2490   # a single withdrawal cannot be more than this


def get_amount():
    """Keep asking until the user enters a positive whole number."""
    while True:
        text = input("Please input your withdraw amount: ")
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("Invalid amount. Please enter a positive whole number.")


def compute_bills(amount):
    """Greedy: use the largest bills first, limited by what the machine holds.
    Returns {denomination: count} or None if the exact amount can't be paid."""
    result = {}
    remaining = amount
    for bill in sorted(machine, reverse=True):
        count = min(remaining // bill, machine[bill])
        if count > 0:
            result[bill] = count
            remaining -= count * bill
    return result if remaining == 0 else None


def main():
    global balance

    print("=== Welcome to the ATM ===")
    amount = get_amount()

    # --- Validation ---
    if amount > MAX_WITHDRAW:
        print(f"Transaction Failed! Maximum withdrawal is ${MAX_WITHDRAW}.")
        return
    if amount > balance:
        print("Transaction Failed! Insufficient balance in your account.")
        return
    if amount > sum(b * c for b, c in machine.items()):
        print("Transaction Failed! Not enough cash in this machine.")
        return
    bills = compute_bills(amount)
    if bills is None:
        print("Transaction Failed! This machine cannot make that exact amount.")
        return

    # --- Update balance and machine cash ---
    balance -= amount
    for bill, count in bills.items():
        machine[bill] -= count

    # --- Output ---
    print("Transaction Successful!")
    print(f"You have received ${amount}")
    for bill, count in bills.items():
        print(f"{count} of ${bill} bill")
    print(f"Your remaining balance: ${balance}")
    print("Remaining in this machine:")
    for bill in sorted(machine, reverse=True):
        print(f"${bill} bill cash: {machine[bill]}")

    # --- Final message ---
    atm_total = sum(b * c for b, c in machine.items())
    print("-" * 35)
    print(f"We have received your request. You received ${amount}.")
    print(f"Total money left in this ATM: ${atm_total}")


if __name__ == "__main__":
    main()
