try:
    names=["sai","uma","moni","deva","anies"]
    index=int(input("Enter the index:"))
    print(names[index])
except IndexError:
    print("Invalid index! Student not found.")
