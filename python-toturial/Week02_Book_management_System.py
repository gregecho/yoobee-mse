class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        
    def display(self):
        return f"{self.title} by {self.author}"
        
class BookManagementSystem:
    def __init__(self, books: dict):
        self.books = books
    
    def remove(self, title:str):
        book = self.books.pop(title)
        print(f"Removed: {book.display()}")
        
    def add(self, title:str, author: str):
        book = Book(title, author)
        self.books[title] = book
        print(f"Added: {book.display()}")
        
    def search(self, title:str):
        book = self.books.get(title)
        if book:
            print(f"Found: {book.display()}")
        else:
            print(f"Book not found.")

        
    def main(self):
        # Parse user's input
        command, _, args = input("""Please input ADD, REMOVE, or SEARCH follow by the book title and author:""").strip().partition(" ")
        command = command.upper()
        
        if command == "ADD":
            # Check for a comma to safely split title and author
            if "," not in args:
                print("Invalid format. Use: ADD title, author")
                return
            
            title, author = args.split(',')
            self.add(title, author)
        elif command == "REMOVE":
            self.remove(args)
        elif command == "SEARCH":
            self.search(args)
        else:
            print("Invalid command. Use ADD, REMOVE, or SEARCH.")

# Declare books as global variable,
# Keys are strings, values are Book
books: dict[str, Book] = {}

# --- Interactive Loop Example ---
while True:
    BookManagementSystem(books).main()
        
    