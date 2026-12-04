def main():
    while True:
        try:
            age = int(input("Please enter your age: "))
            #it doesnt break right after because the age line raised an error already
            break
        except ValueError:
            print("Need to input an integer!\n")
    print(f"Wow, you are {age} years old.")


if __name__ == "__main__":
    main()