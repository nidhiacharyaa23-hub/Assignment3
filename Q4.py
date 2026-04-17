def copy_content():
    content = input("Enter the content you want to copy: ")
    destination = input("Enter the destination file name (e.g., backup.txt): ")

    try:
        import os

        if os.path.exists(destination):
            print(f"Error: The output file '{destination}' already exists.")
            return

        with open(destination, 'w') as dest_file:
            dest_file.write(content)

        print(f"Content successfully written to {destination}.")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

copy_content()
