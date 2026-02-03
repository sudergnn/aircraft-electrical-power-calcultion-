# Aircraft electrical system basic calculation

voltage = float(input("Enter voltage value (V): "))
current = float(input("Enter current value (A): "))

power = voltage * current

print("Electrical Power:", power, "Watt")

if power > 100:
    print("High power consumption detected.")
else:
    print("Power consumption is within normal limits.")
