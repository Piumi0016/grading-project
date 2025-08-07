try:
    marks = float(input("Enter the marks obtained (0-100): "))
    if 0 <= marks <= 100:
        if 75 <= marks <= 100:
            print("Grade: A")
        elif 65 <= marks <= 74:
            print("Grade: B")
        elif 55 <= marks <= 64:
            print("Grade: C")
        elif 35 <= marks <= 54:
            print("Grade: D")
        else:
            print("Grade: F")

    else:
        print("Invalid marks. Please enter marks between 0 and 100.")
        
except ValueError:
    print("Invalid input. Please enter a valid number for marks.")