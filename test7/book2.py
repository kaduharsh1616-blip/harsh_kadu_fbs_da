from bookmodule import Book

books = {}

while True:
    print("\n----- Book Management System -----")
    print("1. Add Book")
    print("2. Delete Book by ID")
    print("3. Display All Books")
    print("4. Search Book by ID")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        bid = int(input("Enter Book ID: "))
        
        if bid in books:
            print("Book ID already exists!")
        else:
            name = input("Enter Book Name: ")
            price = float(input("Enter Book Price: "))
            author = input("Enter Author Name: ")

            books[bid] = Book(bid, name, price, author)
            print("Book Added Successfully!")

    elif choice == 2:
        bid = int(input("Enter Book ID to delete: "))

        if bid in books:
            del books[bid]
            print("Book Deleted Successfully!")
        else:
            print("Book not found!")

    elif choice == 3:
        if len(books) == 0:
            print("No books available.")
        else:
            print("\nBook Details:")
            for book in books.values():
                print(book)

    elif choice == 4:
        bid = int(input("Enter Book ID to search: "))

        if bid in books:
            print("Book Found:")
            print(books[bid])
        else:
            print("Book not found!")

    elif choice == 5:
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice!")