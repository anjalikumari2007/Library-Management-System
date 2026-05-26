def display_books(library, issued_books):
    if not library:
        print("\nNo books available in the library.\n")
        return
    print("\nBooks Available in Library")
    print("-" * 50)
    print("Title","Author","Book ID", sep='              |')
    print("-" * 50)
    for title, details in library.items():
        if title not in issued_books:
            author, book_id = details
            print(title,author,book_id, sep='           |')
    print("-" * 50)


def add_book(library):
    title = str(input("Enter book title: ")).lower()
    if not title:
        print("Book title cannot be empty.")
        return
    
    elif title in library:
        print("Book,",title,",already exists.")
        return

    author = str(input("Enter author name: ")).lower()
    if not author:
        print("Author name cannot be empty.")
        return

    book_id = int(input("Enter book ID: "))
    if not book_id:
        print("Book ID cannot be empty.")
        return

    library[title] = [author, book_id]
    print("Book,",title,",is added successfully.")


def remove_book(library, issued_books):
    title = input("Enter book title to remove: ").lower()
    if not title:
        print("Book title cannot be empty.")
        return
    
    if title not in library:
        print("Book,",title,",is not found.")
        return

    elif title in issued_books:
        print("Cannot remove",title,"as it is currently issued.")
        return
    else:
        library.pop(title)
        print("Book,",title,",is removed successfully.")


def search_book(library,issued_books):
    title = input("Enter book title to search: ").lower()
    if title in library:
        author, book_id = library[title]
        print("Found: ",title,"| Author: ",author,"| ID: ",book_id)
    elif title in issued_books:
        user=issued_books[title]
        print("Book,",title,",is issued to",user)
    else:
        print("Book is not found.")



def issue_book(library, issued_books):
    title = input("Enter book title to issue: ").lower()
    if not title:
        print("Book title cannot be empty.")
        return
    
    if title not in library:
        print("Book,",title,",is not found in library.")
        return

    elif title in issued_books:
        print("Book,",title,",is already issued to someone else.")
        return

    user = input("Enter your name: ").lower()
    if not user:
        print("User name cannot be empty.")
        return

    issued_books[title]=user
    print("Book,",title,", is issued to",user)


def return_book(library, issued_books):
    title = input("Enter book title to return: ").lower()
    if not title:
        print("Book title cannot be empty.")
        return
    
    if not issued_books:
        print("No books are issued.")
        return
    
    elif title not in issued_books:
        print("The book is not issued.")
        if title in library:
            print("\nBook,",title,"is available to issue.")
            Issuing=input("\nWould you like to issue it? y/n: ").lower()
            if Issuing!='y':
                return
            else:
                issue_book(library, issued_books)
    
    elif title in issued_books:
        book_id=input("Enter book ID to return: ")
        if not book_id:
            print("Book ID cannot be empty.")
            return

        author=str(input("Enter author name to return: ")).lower()
        if not author:
            print("Author name cannot be empty.")
            return

        library[title]=[author, book_id]
        issued_books.pop(title)
        print("Book,",title,",is returned successfully.")


def disp_issued(issued_books):
    if not issued_books:
        print("\nNo books are issued.\n")
        return
    print("\nIssued Books")
    print("-" * 50)
    print("Title","Issued To",sep='            |')
    print("-" * 50)
    for title, user in issued_books.items():
          print(title,user,sep='        |')
    print("-" * 50)



def main():
    library = {'1984': ["gerorge orwell",101],'the outsiders':['s e hinton',123],'frankestien':['mary shelly',445]}         
    issued_books = {'white nights':'anjali kumari'}

    while True:
        print("\n------------Welcome To The Library--------------")
        print("1. Display Available Books")
        print("2. Add Book")
        print("3. Remove Book")
        print("4. Search Book")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Display Issued Books")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            display_books(library, issued_books)
        elif choice == "2":
            add_book(library)
        elif choice == "3":
            remove_book(library, issued_books)
        elif choice == "4":
            search_book(library,issued_books)
        elif choice == "5":
            issue_book(library, issued_books)
        elif choice == "6":
            return_book(library, issued_books)
        elif choice == "7":
            disp_issued(issued_books)
        elif choice == "8":
            print("-" * 50)
            print("Thank you for visiting the Library!")
            print("-" * 50)
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


main()
