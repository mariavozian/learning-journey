def main():
    camel = input("camelCase: ")

    print("Snake case: ")

    for c in camel:
        if c.isupper():
            print(f"_{c.lower()}", end="") 
        else:
            print(c, end="")

    print()

main()