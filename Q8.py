'''
Description: A Library Management System to borrow, return, and search for books.
Utilizes file handling to store book inventory and exception handling for safety.
'''

import json
import os

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

class Library:
    def __init__(self, storage_file="library_data.json"):
        self.storage_file = storage_file
        self.books = self.load_books()

    def load_books(self):
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, "r") as f:
                    return json.load(f)
            except: return {}
        return {}

    def save_books(self):
        with open(self.storage_file, "w") as f:
            json.dump(self.books, f, indent=4)

    def add_book(self, title, author, isbn):
        self.books[isbn] = {"title": title, "author": author, "borrowed": False}
        self.save_books()

    def borrow_book(self, isbn):
        if isbn in self.books:
            if not self.books[isbn]["borrowed"]:
                self.books[isbn]["borrowed"] = True
                self.save_books()
                print(f"You have borrowed: {self.books[isbn]['title']}")
            else:
                print("Book is already borrowed.")
        else:
            print("Book not found.")

    def search_book(self, title):
        found = False
        for isbn, info in self.books.items():
            if title.lower() in info['title'].lower():
                status = "Borrowed" if info['borrowed'] else "Available"
                print(f"Found: {info['title']} by {info['author']} | Status: {status}")
                found = True
        if not found: print("No book matches that title.")

def main():
    lib = Library()
    if not lib.books:
        lib.add_book("Python Basics", "S. Gautam", "101")
    
    while True:
        print("\n1. Search | 2. Borrow | 3. Exit")
        choice = input("Select option: ")
        
        if choice == '1':
            t = input("Enter book title to search: ")
            lib.search_book(t)
        elif choice == '2':
            i = input("Enter ISBN to borrow: ")
            lib.borrow_book(i)
        elif choice == '3':
            break
        else:
            print("Invalid Choice.")

main()
