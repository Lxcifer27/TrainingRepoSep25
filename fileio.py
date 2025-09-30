with open("demo.txt", 'w+') as f:
    f.write("Hello World\n")
    f.write("Hello Python\n")

    f.seek(0)

    content = f.read()
    print(content)

with open("demo.txt", 'a+') as f:
    f.write("Hello Amdocs\n")
    f.write("Hello Java\n")

    f.seek(0)

    content = f.read()
    print(content)

    f.close()
    print("File closed ? ", f.closed)

