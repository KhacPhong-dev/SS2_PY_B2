print("--- BLOOD DONOR SCREENING SYSTEM ---")

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Kiểm tra điều kiện
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE.")

    #lý do
    if donor_age < 18 and donor_weight < 50:
        print("Reason: Underage and underweight.")
    elif donor_age < 18:
        print("Reason: Underage.")
    elif donor_weight < 50:
        print("Reason: Underweight.")