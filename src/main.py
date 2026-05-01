from datetime import datetime
from utils import add, substract, multiply, division, power

print("Md. Rifat Hossain")
print(f"Today's Date: {datetime.today().strftime('%Y-%m-%d')}")

print(f"Addition: {add(10,4)}")
print(f"Substraction: {substract(10,4)}")
print(f"Mulltiplication: {multiply(10,4)}")
print(f"Division: {division(10,4)}")
print(f"Power: {power(10,4)}")

#error handling check
print(f"Division: {division(10,0)}")
print(f"Division: {division('10',2)}")

print("Calculator module with error handling executed successfully.")