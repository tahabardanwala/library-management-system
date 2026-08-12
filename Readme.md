Library Management System
=========================

A command-line Library Management System developed in Python using Object-Oriented Programming (OOP). The application manages books and library members, supports book issuing and returning, and persists data using JSON.

Features
--------

*   Add and remove books
    
*   Add and remove library members
    
*   Search books and members by ID
    
*   Issue and return books
    
*   View all books and members
    
*   Maximum of 3 borrowed books per member
    
*   Prevent issuing unavailable books
    
*   Prevent removing borrowed books
    
*   Prevent removing members with borrowed books
    
*   Save library data to JSON
    
*   Load existing library data when the application starts
    
*   Exception handling for invalid operations and user input
    

OOP Design
----------

### Book

Represents an individual book and manages:

*   Book ID
    
*   Title
    
*   Author
    
*   Price
    
*   Availability
    
*   Issue and return operations
    

### Member

Represents a library member and manages:

*   Member ID
    
*   Name
    
*   Email
    
*   Phone number
    
*   Borrowed books
    

### Library

Acts as the central manager for:

*   Books
    
*   Members
    
*   Searching
    
*   Adding and removing records
    
*   Issuing and returning books
    

Concepts Used
-------------

*   Classes and Objects
    
*   Encapsulation
    
*   Private Attributes
    
*   Properties and Setters
    
*   Magic Methods (\_\_str\_\_, \_\_repr\_\_)
    
*   Object Relationships
    
*   Lists of Objects
    
*   Exception Handling
    
*   List Comprehensions
    
*   File Handling
    
*   JSON Serialization and Deserialization
    

Data Persistence
----------------

Library data is stored in JSON format.

The application converts Book and Member objects into dictionaries before saving them and reconstructs the objects when the application starts.

Example:

{"books": 
          {"1": 
                {"title": "Example Book","author": "Author Name","price": 100.0,"availability": true}},
  "members": {"1": 
                  {"name": "Example Member","email": "example@email.com","phone": "1234567890","borrowed\_books": \[\]}}}

Project Structure
-----------------
```text
library-management-system/
├── main.py
├── library_example.json
├── .gitignore
└── README.md
```

### main.py

Contains the Library Management System, including the Book, Member, and Library classes and the command-line interface.

### library\_example.json

Example data demonstrating the JSON structure used by the application.

### .gitignore

Contains files and directories that should not be tracked by Git.

Requirements
------------

*   Python 3.x
    

The project uses Python's built-in json module and does not require external packages.

Running the Application
-----------------------

Clone the repository:

git clone https://github.com/tahabardanwala/library-management-system.git

Navigate to the project directory:

cd library-management-system

Run the application:

python main.py

Application Menu
----------------

\========== LIBRARY MANAGEMENT SYSTEM ==========

1.  Add Book
    
2.  Remove Book
    
3.  Add Member
    
4.  Remove Member
    
5.  Search Book
    
6.  Search Member
    
7.  Issue Book
    
8.  Return Book
    
9.  View all Books
    
10.  View all Members
    
0.  Exit
    

Error Handling
--------------

The application uses exception handling to manage invalid operations, including:

*   Invalid book or member IDs
    
*   Unavailable books
    
*   Returning books that were not borrowed
    
*   Borrowing more than three books
    
*   Removing borrowed books
    
*   Removing members with borrowed books
    
*   Invalid user input

    
Future Improvements
-------------------

*   Separate the application into multiple modules
    
*   Add stronger input validation
    
*   Add email and phone number validation
    
*   Add automated tests
    
*   Add SQLite or other database support
    
*   Add borrowing history and due dates
    
*   Add a graphical or web interface


What I Learned
--------------

This project helped me develop practical experience with:

*   Designing applications using Object-Oriented Programming
    
*   Creating and working with classes and objects
    
*   Applying encapsulation using private attributes
    
*   Using properties and setters to control access to object data
    
*   Understanding object relationships and communication between classes
    
*   Managing collections of objects using lists
    
*   Implementing exception handling and input validation
    
*   Working with list comprehensions
    
*   Reading and writing JSON files
    
*   Converting Python objects to JSON-compatible data and reconstructing objects from JSON
    
*   Building a command-line application with a menu-driven interface
    
*   Using Git and GitHub for version control and project management
      

Author
------

Taha Bardanwala

Developed as a Python and Object-Oriented Programming project.
