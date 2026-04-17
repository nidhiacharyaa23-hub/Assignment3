import csv

class Staff:
    def __init__(self, emp_id, full_name, address, phone_number,
                 marital_status, dependents, salary):
        self.emp_id = emp_id
        self.full_name = full_name
        self.address = address
        self.phone_number = phone_number
        self.marital_status = marital_status
        self.dependents = dependents
        self.salary = salary

    def to_list(self):
        return [
            self.emp_id,
            self.full_name,
            self.address,
            self.phone_number,
            self.marital_status,
            self.dependents,
            self.salary
        ]


def write_to_csv(staff_list, filename="staff.csv"):
    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Emp ID", "Full Name", "Address", "Phone Number",
                "Marital Status", "Dependents", "Salary"
            ])

            for staff in staff_list:
                writer.writerow(staff.to_list())

        print("Data successfully written to staff.csv")

    except Exception as e:
        print("Error writing to file:", e)


def read_from_csv(filename="staff.csv"):
    try:
        with open(filename, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print("\t".join(row))

    except FileNotFoundError:
        print("File not found. Please create the file first.")
    except Exception as e:
        print("Error reading file:", e)


def main():
    staff_members = []

    try:
        n = int(input("Enter number of staff members: "))

        for i in range(n):
            print(f"\nEnter details for staff {i+1}")
            emp_id = input("Emp ID: ")
            full_name = input("Full Name: ")
            address = input("Address: ")
            phone_number = input("Phone Number: ")
            marital_status = input("Marital Status: ")
            dependents = input("Dependents: ")
            salary = input("Salary: ")

            staff_members.append(
                Staff(emp_id, full_name, address, phone_number,
                      marital_status, dependents, salary)
            )

        write_to_csv(staff_members)

    except ValueError:
        print("Invalid input! Number of staff must be an integer.")
    except Exception as e:
        print("Unexpected error:", e)

    # View data
    print("\nStaff List:\n")
    read_from_csv()


if __name__ == "__main__":
    main()
    
