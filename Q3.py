'''
Description: This program performs arithmetic operations on a list of integers 
provided by the user and logs the results into a file with a timestamp. 
It displays the file content upon exit.
'''

import datetime
import os

def perform_calculations():
    log_file = "calculation_log.txt"
    
    while True:
        try:
            print("\n--- Math Operations Logger ---")
            user_input = input("Enter integers separated by space (or 'exit' to quit): ")
            
            if user_input.lower() == 'exit':
                break
                
            numbers = [int(x) for x in user_input.split()]
            
            if not numbers:
                print("Please enter at least one number.")
                continue

            total_sum = sum(numbers)
            product = 1
            for n in numbers:
                product *= n
            
            now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            result_entry = f"[{now}] Numbers: {numbers} | Sum: {total_sum} | Product: {product}\n"
            
            with open(log_file, "a") as f:
                f.write(result_entry)
            print("Results saved to log.")

        except ValueError:
            print("Invalid input! Please enter integers only.")

    print("\n--- Displaying Log History ---")
    if os.path.exists(log_file):
        with open(log_file, "r") as f:
            print(f.read())
    else:
        print("No logs found.")

perform_calculations()
