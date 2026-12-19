#handles operations related to books


#two functions to add and view books

#1 add a new book to the library
def add_book(books):

    book_title = input("Title: ")
    book_author = input("Author: ")

    #keep asking until the user enters a valid year
    while True:
        try:
            publication_year = int(input("Year: "))
            break
        except ValueError:
            print("Please enter a valid number for the year.")

    book_genre = input("Genre: ")

    # Store the book information in a dictionary
    new_book = {
        "title": book_title,
        "author": book_author,
        "year": publication_year,
        "genre": book_genre
    }
    # add the dictionary to the list of books
    books.append(new_book)
    print("Book added successfully")

#2 view all books
#display all books in the library
def view_books(books):
    #check if the library is empty
    if len(books) == 0:
        print("Your library is empty.")
        return
    print(f"\n--- Your Library ({len(books)} books) ---")

    #print the column heading with fixed spacing
    print(f"{'Title :<25'}{'Author':<25}{'Year':<25}{'Year':<8}{'Genre':<30}")
    print("-" * 78)

    #go through each book and display its information
    for book in books: #left-align the text withing a space of 25
        print(f"{book['title']:<25}{book['author']:<25}{book['year']:<8}{book['genre']:<20}")
        

#search and delete books
#1 search for a book

#search for books by title or author
def search_books(books):

    search_term = input("Enter a title or author: ").lower()

    #create an emoty list for matching books
    matching_books = []
    for book in books:
        #check if the search term is in the title or author
        if search_term in book["title"].lower() or search_term in book["author"].lower():
            matching_books.append(book)

    #check if any matching books were found
    if len(matching_books) == 0:
        print("No mathcing books found.")

    else:
        view_books(matching_books)

    #reuse the previous view_books() function
    #to display the matching books instead of writing
    #the same printing code again
    #partial title is enough
    #finds all matching books
    #uses "in"


#2 delete a book form the library
def delete_book(books):
    title_to_delete = input("Enter the title of the book to delete: ").lower()

    #go through the books to find the matching title
    for book in books:

        if book["title"].lower() == title_to_delete:

            #remove the matching book from the list
            books.remove(book)
            print("Book deleted successfully.")
            return
    #this message is printed if no matching book is found
    print("Book not found in the library.")
# uses "==" 
# full title must match 
# removes the first matching book
#For example, searching for "Harry" can display
# all Harry Potter books, 
# but deleting requires the full title. 
# This prevents accidentally deleting a different book