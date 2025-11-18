def sim_service():
    balance = 50.0
    call_rate_per_min = 2.5
    sms_cost = 0.5
    while True:
        print("\nSIM Caller Service\n1. Make Call\n2. Send SMS\n3. Check Balance\n4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            number = input("Enter number to call: ").strip()
            try:
                mins = float(input("Enter duration in minutes: ").strip())
                if mins <= 0:
                    print("Duration must be positive.")
                    continue
            except ValueError:
                print("Invalid duration.")
                continue
            cost = mins * call_rate_per_min
            if cost > balance:
                print(f"Insufficient balance. Call cost {cost:.2f}, balance {balance:.2f}")
            else:
                balance -= cost
                print(f"Calling {number} for {mins:.2f} minutes. Cost {cost:.2f}. New balance {balance:.2f}")
        elif choice == "2":
            number = input("Enter recipient number: ").strip()
            text = input("Enter message: ").strip()
            cost = sms_cost
            if cost > balance:
                print(f"Insufficient balance. SMS cost {cost:.2f}, balance {balance:.2f}")
            else:
                balance -= cost
                print(f"Sent SMS to {number}. Cost {cost:.2f}. New balance {balance:.2f}")
        elif choice == "3":
            print(f"Current balance: {balance:.2f}")
        elif choice == "4":
            print("Exiting. Goodbye.")
            break
        else:
            print("Invalid option. Please choose 1-4.")

if __name__ == "__main__":
    sim_service()
