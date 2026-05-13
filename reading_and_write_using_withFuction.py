with open("profile.txt","w+") as f:
    f.write('''multiple lines demostation''')
    f.seek(0)
    print(f.read())
    f.seek(0)
    print()
    print(f.readlines())