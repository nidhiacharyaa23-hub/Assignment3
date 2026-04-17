''' 
Description: This program reads student records from a CSV file 
named "records.csv" and displays the details in a readable format.
'''

import csv 

def read_student_records():
    file_path = 'records.csv'
    
    try:
        with open(file_path, mode='r', newline='') as file:
            csv_reader = csv.DictReader(file)
            
            print(f"{'Name':<20} {'Roll No':<10} {'Program':<15} {'Year':<6} {'Group'}")
            print("-" * 60)
            
            for row in csv_reader:
                # Access data using the header names
                print(f"{row['student_name']:<20} {row['roll_no']:<10} {row['program']:<15} {row['year']:<6} {row['group']}")
                
    except FileNotFoundError:
        print("Error: The file 'records.csv' was not found. Please ensure it exists.")
    except KeyError as e:
        print(f"Error: Missing column in CSV: {e}")

read_student_records()
