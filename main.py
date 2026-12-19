#displays the menu and calls our functions.

#import finctions for reading and writing files
from library_app.file_handler import load_library, save_library
from library_app.file_handler import export_to_csv, import_from_csv

#import functions for managing books
from library_app.book_operations import add_book, view_books
from library_app.book_operations import search_books, delete_book

#display the menu and return the user's choice
def main_menu():

    print("\n===== Personal Library Manager =====")
    print("1. Add a book")
    print("2. View all books")
    print("3. Search books")
    print("4. Delete a book")
    print("5. Export to CSV")
    print("6. Import from CSV")
    print("7. Exit")

    user_choice = input("Choose an option: ")

    return user_choice


#main function of the program
def main():
    library_filepath = "data/library.json"

    #load previously saved books
    books= load_library(library_filepath)
    #create the JSON file if this is the first run
    save_library(library_filepath, books)
    #keep fisplaying the menu until the user exits
    while True:
        user_choice = main_menu()
        if user_choice == "1":
            add_book(books)

            #save the library after adding a book
            save_library(library_filepath, books)

        elif user_choice == "2":
            view_books(books)
        elif user_choice == "3":
            search_books(books)
        elif user_choice == "4":
            delete_book(books)
            #save the library after delting a book
            save_library(library_filepath, books)
        elif user_choice == "5":
            csv_filepath = input("Enter CSV filename: ")
            export_to_csv(books, csv_filepath)
        elif user_choice == "6":
            csv_filepath = input("Enter CSV filename: ")
            imported_books = import_from_csv(csv_filepath)
            #add imported books to the existing library
            books.extend(imported_books)
            #save the updated library
            save_library(library_filepath, books)

        elif user_choice == "7":
            print("Goodbye")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the program when main.py is executed
if __name__ == "__main__":#ensures that the program starts when we directly execute main.py

    main()


