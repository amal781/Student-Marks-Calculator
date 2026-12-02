# Student Marks Calculator
# Challenge 16 - Algorithmic Thinking with Python

def get_marks(subject):
    """Read and validate marks for one subject (0 to 100)."""
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Please enter marks between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    print("STUDENT MARKS CALCULATOR")
    print("------------------------")

    mathematics = get_marks("Mathematics")
    python = get_marks("Python")
    chemistry = get_marks("Chemistry")

    total = mathematics + python + chemistry
    average = total / 3

    if average >= 80:
        grade = "A"
    elif average >= 60:
        grade = "B"
    else:
        grade = "C"

    print("\n----- FINAL RESULT -----")
    print(f"Mathematics : {mathematics:g}")
    print(f"Python      : {python:g}")
    print(f"Chemistry   : {chemistry:g}")
    print(f"Total Marks : {total:g} / 300")
    print(f"Average     : {average:.2f}")
    print(f"Grade       : {grade}")
    print("------------------------")

if __name__ == "__main__":
    main()
