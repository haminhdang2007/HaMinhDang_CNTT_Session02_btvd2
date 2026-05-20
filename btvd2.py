print("=== BLOOD DONOR SCREENING SYSTEM ===")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))
if donor_age >= 18 and donor_weight >= 50:
    print("ĐỦ ĐIỀU KIỆN hiến máu.")
else:
    print("KHÔNG ĐỦ ĐIỀU KIỆN.")
    if donor_age < 18:
        print("Lý do: Chưa đủ 18 tuổi.")
    if donor_weight < 50:
        print("Lý do: Cân nặng dưới 50kg.")
# sai o cho dung or 