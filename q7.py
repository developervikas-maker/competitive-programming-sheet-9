name = "Suyash"
print(name)

def fun():
    global name
    print(name)
    name = "Chaudhary"
    print("Python")

fun()
print(name)