'''
Description: This program defines a 'Learner' class to store student information
and uses an object to take user input and display the stored details.
'''

class Learner:
    def __init__(self, roll_no, full_name, address, enrollment_year, program, group):
        self.roll_no = roll_no
        self.full_name = full_name
        self.address = address
        self.enrollment_year = enrollment_year
        self.program = program
        self.group = group

    def display_details(self):
        print("\n--- Learner Profile ---")
        print(f"Roll No: {self.roll_no}")
        print(f"Full Name: {self.full_name}")
        print(f"Address: {self.address}")
        print(f"Enrollment Year: {self.enrollment_year}")
        print(f"Program: {self.program}")
        print(f"Group: {self.group}")

def main():
    print("Please enter Learner Details:")
    r = input("Roll No: ")
    n = input("Full Name: ")
    a = input("Address: ")
    y = input("Enrollment Year: ")
    p = input("Program: ")
    g = input("Group: ")

    student = Learner(r, n, a, y, p, g)

    student.display_details()

main()
