#handles reading and writing  files
#(JSON)
#start with two functions:
#1 loading
#2 saving the library

#1 load the library

import os # to check if the file exists
import json # to read and save the books from JSON
import csv 

#read the saved books form the JSON file
def load_library(filepath):

    # if the file doesnt exist, return an empty library
    if not os.path.exists(filepath):
        #os.path.exists() 
        #checks whether a file or folder exists
        return []

    try:
        #open the file in reading mode
        with open(filepath, "r", encoding= "utf-8") as library_file:
            #"r" reading mode
            books = json.load(library_file)
            #json.load()
            #converts JSON data into Python data.
        return books

    # if the JSON file is corrupted, return an empty library
    except json.JSONDecodeError:# handles invalid JSON data
        print("The library file is corrupted.")
        return[]


#2 save the library
#save the current list of books to the JSON file
def save_library(filepath, books):
    #create the data folder if it does not exist

    folder_name = os.path.dirname(filepath)
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)

    #open the file in writing mode
    with open(filepath, "w", encoding = "utf-8") as library_file:
        #"w" writing mode
        #with open() automatically closes the file after use.
        #save the books with readable indentation
        json.dump(books, library_file, indent=4)
        #indent=4 makes the saved JSON readable
        #json.dump()
        #saves python data as JSON

#export the books to a csv file
def export_to_csv(books, filepath):
    #Define the column names of the csv file
    column_names = ["title", "author", "year", "genre"]

    try:
        #open the CSV file in writing mode
        with open(filepath, "w", newline= "", encoding="utf-8") as csv_file:
            #create a writer for the book dictionaries
            csv_writer = csv.DictWriter(csv_file, fieldnames=column_names)
            #csv.DictWriter=writes dictionaries to a CSV file
            #write thr column names
            csv_writer.writeheader()
            #write all books to the CSV file
            csv_writer.writerows(books)#writes all books at once

        print("Library exported successfully")
    except OSError:
        print("The CSV file could not be saved.")


#import books from a CSV file
def import_from_csv(filepath):
    imported_books = []

    try:
        #open the csv file in reading mode
        with open(filepath, "r", encoding="utf-8") as csv_file:
            #read each row as a dictionary
            csv_reader = csv.DictReader(csv_file)

            for book in csv_reader:
                #csv stores values as strings, so convert year to integer
                book["year"] = int(book["year"])
                #add the book to the list
                imported_books.append(book)

        print("Books imported successfully")
        return imported_books

    except FileNotFoundError:
        print("The CSV file does not exist.")
        return []
    except ValueError:
        print("The CSV file contains an invalid year.")
    except KeyError:#handles missing dictionary keys
        print("The CSV file has missing columns.")
        return []
    except OSError:#handles file related errors
        print("The CSV file could not be opened.")
        return []
    


                


        



