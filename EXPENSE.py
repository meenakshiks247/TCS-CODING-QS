"""Enter your total income: 5000
Type of material: Food
Expenditure: 100
Type of material: Mobile
Expenditure: 200
Type of material: Electricity
Expenditure: 500
Type of material: done'''

'''--- output Summary ---
Total Income: 5000.00
Total Expenditure: 800.00
Total Savings: 4200.00

Expenditure Details:
Food: ₹100.00
Mobile: ₹200.00
Electricity: ₹500.00

"""

def main():
    income = float(input("Enter your total income: "))
    materials = []
    amounts = []
    total_expenditure = 0.0

    for _ in range(100):
        material = input("Enter type of material (or 'done' to finish): ")
        if material.lower() == "done":
            break
        amount = float(input(f"Enter expenditure on {material}: "))
        materials.append(material)
        amounts.append(amount)
        total_expenditure += amount

    savings = income - total_expenditure

    print("\n--- Summary ---")
    print(f"Total Income: ₹{income:.2f}")
    print(f"Total Expenditure: ₹{total_expenditure:.2f}")
    print(f"Total Savings: ₹{savings:.2f}")

    print("\nExpenditure Details:")
    for mat, amt in zip(materials, amounts):
        print(f"{mat}: ₹{amt:.2f}")

if __name__ == "__main__":
    main()

