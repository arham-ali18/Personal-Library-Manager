import streamlit as st
import json
import os

data_file = "library.txt"

# Load and Save Functions (unchanged)
def load_library():
    if os.path.exists(data_file):
        with open(data_file, "r") as file:
            return json.load(file)
    else:
        return []

def save_library(library):
    with open(data_file, "w") as file:
        json.dump(library, file)

# Modified Functions for Streamlit
def add_book(library):
    st.subheader("Add a New Book")
    title = st.text_input("Enter the title of the book")
    author = st.text_input("Enter the author of the book")
    publication_year = st.number_input("Enter the publication year", min_value=0, step=1)
    genre = st.text_input("Enter the genre of the book")
    read = st.checkbox("Have you read the book?")

    if st.button("Add Book"):
        new_book = {
            "title": title,
            "author": author,
            "publication_year": publication_year,
            "genre": genre,
            "read": read
        }
        library.append(new_book)
        save_library(library)
        st.success(f"Book '{title}' added successfully!")

def remove_book(library):
    st.subheader("Remove a Book")
    title = st.text_input("Enter the title of the book to remove")
    if st.button("Remove Book"):
        initial_length = len(library)
        library[:] = [book for book in library if book["title"].lower() != title.lower()]
        if len(library) < initial_length:
            save_library(library)
            st.success(f"Book '{title}' removed successfully!")
        else:
            st.error(f"Book '{title}' not found in the library.")

def search_library(library):
    st.subheader("Search Library")
    search_by = st.selectbox("Search by", ["title", "author"])
    search_term = st.text_input(f"Enter the {search_by} to search")
    
    if st.button("Search"):
        results = [book for book in library if search_term.lower() in book[search_by].lower()]
        if results:
            for book in results:
                status = "Read" if book['read'] else "Unread"
                st.write(f"{book['title']} by {book['author']} ({book['publication_year']}) - {book['genre']} - {status}")
        else:
            st.warning(f"No books found with matching {search_by}: '{search_term}'.")

def display_all_books(library):
    st.subheader("All Books")
    if library:
        for book in library:
            status = "Read" if book['read'] else "Unread"
            st.write(f"{book['title']} by {book['author']} ({book['publication_year']}) - {book['genre']} - {status}")
    else:
        st.info("The library is empty.")

def display_statistics(library):
    st.subheader("Library Statistics")
    total_books = len(library)
    read_books = len([book for book in library if book['read']])
    percentage_read = (read_books / total_books) * 100 if total_books > 0 else 0

    st.write(f"Total books: {total_books}")
    st.write(f"Read books: {read_books}")
    st.write(f"Percentage read: {percentage_read:.2f}%")

# Main App
def main():
    st.title("Personal Library Manager")
    library = load_library()

    menu = ["Add Book", "Remove Book", "Search Library", "Display All Books", "Display Statistics"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Add Book":
        add_book(library)
    elif choice == "Remove Book":
        remove_book(library)
    elif choice == "Search Library":
        search_library(library)
    elif choice == "Display All Books":
        display_all_books(library)
    elif choice == "Display Statistics":
        display_statistics(library)

if __name__ == "__main__":
    main()