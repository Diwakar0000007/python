
class Book:
    
    def __init__(self, title, author, availability):
        self.title = title
        self.author = author
        self.availability = availability
            
    
    def borrow_book(self):
        self.availability = False
    
    def return_book(self):
        self.availability = True
        
    
    def display_book(self):
        print("Title: ", self.title)
        print("Author: ", self.author)
        print("Availability: ", "Available" if self.availability else "Not Available")
    

class Library:
    
    def __init__(self):
        self.books = []
    
    
    def add_book(self, book):
        self.books.append(book)
    
    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print(f"{book.title} Removed")
                break
        else:
            print("Book not found")
        
    def borrow_book(self, title):
        for book in self.books:
            if book.title == title:
                if book.availability:
                    book.borrow_book()
                    print(f"{book.title} has been borrowed")
                    break
                else:
                    print(f"{book.title} is not available")
                    break
        else:
            print("Book not found")
        
    
    def return_book(self, title):
        for book in self.books:
            if book.title == title:
                if not book.availability:
                    book.return_book()
                    print(f"{book.title} has been returned")
                    break
                else:
                    print(f"{book.title} was not borrowed")
                    break
        else:
            print("Book not found")
    
    
    def display_books(self):
        for book in self.books:
            book.display_book()


def main():
    
    library = Library()
    while True:
        print("\nLibrary Management System")
        print("=========================")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Display Books")
        print("6. Exit")
        
        option = int(input("\nEnter the option: \n"))
        if option==1:
            title = input("Enter the title of the book: ")
            author = input("Enter the author of the book: ")
            availability = input("Enter the availability of the book(True/False): ") == "True"               
            book = Book(title, author, availability)
            library.add_book(book)
        elif option==2:
            title = input("Enter the title of the book: ")
            library.remove_book(title)
        elif option==3:
            title = input("Enter the title of the book: ")
            library.borrow_book(title)
        elif option==4:
            title = input("Enter the title of the book: ")
            library.return_book(title)
        elif option==5:
            library.display_books()
        elif option==6:
                break
        else:
                print("Invalid Option")
                

if __name__ == "__main__":
    main()
