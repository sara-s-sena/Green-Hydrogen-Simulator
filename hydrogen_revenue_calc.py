# PROJECT: Green Hydrogen Production Simulation (Educational Practice)
# DATE: 2026-02-20
# STUDENT: Sara Sena - AI Engineering Student
# CONTEXT: Inspired by the Fortescue project in Porto do Pecém, Brazil.
# DESCRIPTION: A simulation script to practice basic Python logic and financial math.


# 1. DATA INPUT (Taking information from the user)
power = input("How many Megawatts are we using today? ")
power_as_number = float(power)

# 2. PRODUCTION LOGIC (Converting energy to hydrogen)
hydrogen = power_as_number * 0.8

# 3. FINANCIAL LOGIC (Calculating the money)
# Sales price: $5.00 | Electricity cost: $2.00
revenue = hydrogen * 5.00
cost = power_as_number * 2.0
profit = revenue - cost       

# 4. REPORTING (Displaying results in the Terminal)
print(f"--- DAILY REPORT ---")
print(f"Total Green Hydrogen produced: {hydrogen} units")
print(f"Total Revenue for Fortescue: ${revenue}")
print(f"Net Profit for Fortescue: ${profit}")