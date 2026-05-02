import datetime
from utils import add, subtract, multiply, safe_divide

name = "Alex Emon Halder"
today = datetime.date.today()

print("================================")
print("Name:", name)
print("Date:", today)
print("================================")

print("Add:", add(5, 3))
print("Subtract:", subtract(10, 4))
print("Multiply:", multiply(6, 2))
print("Divide:", safe_divide(10, 0))
print("================================")
