 #Reading three numbers in a single line using map() and split()
num1, num2, num3 = map(int, input("Enter three numbers: ").split())

# Finding the product
product = num1 * num2 * num3

# Printing the result
print("Product =", product)


s1 = input("plz enter the name the string ")
s2 = input("plz enter the string 2 sir")
if s2 in s1 :
    print("fpund")
else :
    print("not found")
    
    
# Function to reverse vowels
s = input("Enter a string: ")

vowels = "aeiouAEIOU"
vowel_list = [ch for ch in s if ch in vowels]

result = ""

for ch in s:
    if ch in vowels:
        result += vowel_list.pop()   # take vowels in reverse order
    else:
        result += ch
        
        
        


print("String after reversing vowels:", result)