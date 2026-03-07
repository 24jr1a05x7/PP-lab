units = [
    "inches",
    "yards",
    "miles",
    "millimetres",
    "centimetres",
    "meters",
    "kilometres"]
factors = [
    12,           
    1/3,         
    1/5280,      
    304.8,        
    30.48,       
    0.3048,       
    0.0003048   ]
feet = float(input("Enter length in feet: "))
print("\nChoose conversion option:")
for i in range(len(units)):
    print(f"{i+1}. {units[i]}")
choice = int(input("Enter your choice (1-7): "))
if 1 <= choice <= len(units):
    result = feet * factors[choice - 1]
    print(f"\nLength from feet to {units[choice - 1]} = {result}")
else:
    print("Invalid choice!")
