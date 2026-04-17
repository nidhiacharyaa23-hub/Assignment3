'''
Description: This program takes user input for student details 
and appends them as a new row in "records.csv".
'''

import csv

def append_student_record():
    file_path = 'records.csv'
    
    print("--- Enter Student Details ---")
    name = input("Enter Student Name: ")
    roll = input("Enter Roll No: ")
    prog = input("Enter Program (e.g., BSc CS): ")
    year = input("Enter Year: ")
    grp  = input("Enter Group: ")

    try:
        with open(file_path, mode='a', newline='') as file:
            writer = csv.writer(file)
            
            writer.writerow([name, roll, prog, year, grp])
            
        print("\nRecord added successfully!")

    except Exception as e:
        print(f"An error occurred: {e}")

append_student_record()
