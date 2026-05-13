try:
    a=78
    b=10
    c=a/0
except ZeroDivisionError:
    print("dividing by zero")
else:
    print(c)
finally:
    print("program completed")
#ValueError
try:
    a=int("ten")
except ValueError:
    print("give numbers only")
else:
    print(a)
finally:
    print("Programe completed")
    



