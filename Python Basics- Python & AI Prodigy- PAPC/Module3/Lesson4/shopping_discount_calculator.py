# ================================
# SHOPPING DISCOUNT CALCULATOR
# ================================

# ---------- PART 1: retry loop ----------
valid = False
while not valid:
    # ---------- PART 2: input and calculation ----------
    try:
        bill = float(input("Enter the bill amount: "))
        discount_percent = float(input("Enter the discount percent: "))
        people = int(input("Enter the number of people: "))

        discount_amount = bill * discount_percent / 100
        final_bill = bill - discount_amount
        each_person_pays = final_bill / people

    # ---------- PART 3: handle errors ----------
    except ValueError:
        print("Please type numbers only.")
    except ZeroDivisionError:
        print("The number of people cannot be 0.")

    # ---------- PART 4: else and finally ----------
    else:
        print(f"Final bill: ${final_bill:.2f}")
        print(f"Each person pays: ${each_person_pays:.2f}")
        valid = True
    finally:
        print("Attempt finished.")