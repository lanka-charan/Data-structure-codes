a, b = 25, 7
print(f"Addition: {a+b}")
print(f"Subtraction: {a-b}")
print(f"Multiplication: {a*b}")
print(f"Division: {a/b}")
print(f"Floor Division: {a//b}")
print(f"Modulus: {a%b}")
length, width = 12, 8
area = length * width
print(f"Rectangle Area: {area}")
perimeter = 2 * (length + width)
print(f"Perimeter: {perimeter}")
principal = 10000
rate = 5.5
time = 3
interest = (principal * rate * time) / 100
print(f"Principal: ₹{principal}")
print(f"Rate: {rate}%")
print(f"Time: {time} years")
print(f"Simple Interest: ₹{interest:.2f}")
text = "BSc Computer Science"
print(f"Original: {text}")
print(f"Length: {len(text)}")
print(f"Uppercase: {text.upper()}")
print(f"Lowercase: {text.lower()}")
print(f"Title case: {text.title()}")
num_str = "123"
num_int = int(num_str)
num_float = float(num_str)
print(f"String: {num_str}, type: {type(num_str)}")
print(f"Integer: {num_int}, type: {type(num_int)}")
print(f"Float: {num_float}, type: {type(num_float)}")
a, b = True, False
print(f"a AND b: {a and b}")
print(f"a OR b: {a or b}")
print(f"NOT a: {not a}")
print(f"a == b: {a == b}")
print(f"a != b: {a != b}")
x, y = 10, 20
print(f"Before: x={x}, y={y}")
x, y = y, x
print(f"After swap: x={x}, y={y}")
