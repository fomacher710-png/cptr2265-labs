# main.py - run the monthly billing
# usage: python main.py

import parking
from parking import ParkingManager, Report

pm = ParkingManager(None, False, True)
pm.load("data/permits.csv")
pm.add_violation("S1002", "NP")
pm.add_violation("S1002", "WL")
pm.add_violation("F2001", "FL")
pm.add_violation("V3001", "HC")
pm.add_violation("V3001", "XX")

print("MCTC PARKING SERVICES - PERMIT BILLING")
print("=" * 105)
print(
    "Name                Type           Lot    Period                    Permit       Tax     Fines     Total"
)
print("-" * 105)
for line in pm.doIt():
    print(line)
print("-" * 105)
print(Report().summary())
print()
print("VEHICLES")
for line in pm.vehicle_report():
    print(line)
if len(parking.ERRS) > 0:
    print()
    print("ERRORS")
    for e in parking.ERRS:
        print("  " + e)
