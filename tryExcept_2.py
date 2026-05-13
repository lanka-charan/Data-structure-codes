try:
    l=[90,"ten",40]
    a=l[0]+int(l[1])
except IndexError:
    print("error in index")
except TypeError:
    print("error in values")
except ValueError:
    print("ERROR(give same data type)")
else:
    print(a)
finally:
    print("Programe completed")