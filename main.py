#Library Management System (OOP)
import json


class Book:
    def __init__(self, book_id , title , author , price):
        self.__id = book_id
        self.__title = title
        self.__author = author
        self.__price = price
        self.__availability = True
    def __str__(self):
        return f"{self.id} - {self.title} by {self.author} for ₹{self.price}"
    def __repr__(self):
        return f"{self.id}-{self.title}-{self.author}-{self.price}"
    @property
    def id(self):
        return self.__id
    @property
    def title(self):
        return self.__title
    @property
    def author(self):
        return self.__author
    @property
    def price(self):
        return self.__price
    @property
    def availability(self):
        return self.__availability
    @availability.setter
    def availability(self, value):
        if not isinstance(value, bool):
            raise ValueError("Enter a valid boolean value")
        self.__availability = value
    def issue_book(self):
        if not self.__availability:
            raise ValueError('Book not available')
        self.__availability = False
        print('Book Issued')
    def return_book(self):
        if self.__availability:
            raise ValueError('Book was never issued')
        self.__availability = True
        print('Book returned')


class Member:
    def __init__(self , member_id , name , email, phone):
        self.id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.__books = []
    def __str__(self):
        return f"id: {self.id} - Name: {self.name} - Books: {self.__books} - Email: {self.email} - Ph.No: {self.phone}"
    def __repr__(self):
        return f"{self.id}-{self.name}-{self.email}-{self.phone}"
    @property
    def books(self):
        return self.__books
    def load_books (self , books):
        self.__books = books
    def borrow_book(self , book):
        if not isinstance(book, Book):
            raise ValueError("Enter a valid Book")
        if len(self.__books) >= 3:
            raise ValueError('You Cannot borrow more than three books')
        book.issue_book()
        self.__books.append(book)
    def give_back_book(self , book):
        if not isinstance(book, Book):
            raise ValueError("Enter a valid Book")

        if len(self.__books) == 0:
            raise ValueError('You Have not Borrowed any books')
        if book not in self.__books:
            raise ValueError(f'This Book was not borrowed by {self.name}')
        book.return_book()
        self.__books.remove(book)

class Library:
    def __init__(self, name):
        self.name = name
        self.__book_list = []
        self.__member_list = []
    def __str__(self):
        return f"The {self.name} library"
    def __len__(self):
        return len(self.__book_list) + len(self.__member_list)
    @property
    def book_list(self):
        return self.__book_list
    @property
    def member_list(self):
        return self.__member_list
    def add_book(self, book_id , book_title , book_author , book_price):
        for book in self.__book_list:
            if book_id == book.id:
                raise ValueError('Book ID is already taken')
        book = Book(book_id , book_title , book_author , book_price)
        self.__book_list.append(book)
    def find_book(self, book_id):
        for bk in self.__book_list:
            if bk.id == book_id:
                return bk
        raise ValueError('Book not found')
    def add_member(self, member_id , name , email , phone ):
        for member in self.__member_list:
            if member_id == member.id:
                raise ValueError('Member ID is already taken')
        member_temp = Member(member_id , name , email , phone )
        self.__member_list.append(member_temp)
    def find_member(self, member_id):
        for mr in self.__member_list:
            if mr.id == member_id:
                return mr
        raise ValueError('Member not found')

    def remove_book(self, bk_id):
        bk = self.find_book(bk_id)

        if bk.availability is False:
            raise ValueError("Book is currently borrowed")

        self.__book_list.remove(bk)
    def remove_member(self, member_id):
            member = self.find_member(member_id)
            if len(member.books) != 0:
                raise ValueError(f"Ask {member.name} to return borrowed books before he/she is removed")
            self.__member_list.remove(member)
            print('Member removed')
    def issue_book(self , member_id , book_id ):
        member = self.find_member(member_id)
        book = self.find_book(book_id)
        member.borrow_book(book)

    def return_book(self , member_id , book_id ):
        member = self.find_member(member_id)
        book = self.find_book(book_id)
        member.give_back_book(book)

def convert_to_Json(library):
    temp_dict=dict()
    temp_dict['books'] = dict()
    for book in library.book_list:
        temp_dict['books'][book.id] = dict()
        temp_dict['books'][book.id]['title']=book.title
        temp_dict['books'][book.id]['author'] = book.author
        temp_dict['books'][book.id]['price'] = book.price
        temp_dict['books'][book.id]['availability'] = book.availability
    temp_dict['members'] = dict()
    for member in library.member_list:
        temp_dict['members'][member.id] = dict()
        temp_dict['members'][member.id]['name'] = member.name
        temp_dict['members'][member.id]['email'] = member.email
        temp_dict['members'][member.id]['phone'] = member.phone
        temp_dict['members'][member.id]['borrowed_books'] = [book.id for book in member.books]
    print(temp_dict)
    with open('library_example.json', 'w') as file:
        json.dump(temp_dict, file)
def json_to_object(library):
    with open('library_example.json', 'r') as file:
        temp_dict = json.load(file)
    for key , content in temp_dict['books'].items():
        library.add_book(int(key), content['title'], content['author'] , content['price'])
        temp = library.find_book(int(key))
        temp.availability = bool(content['availability'])
    for member_id , content in temp_dict['members'].items():
        library.add_member(int(member_id), content['name'], content['email'], content['phone'])
        temp_member = library.find_member(int(member_id))
        temp_list = [library.find_book(item) for item in content['borrowed_books']]
        temp_member.loadbooks(temp_list)




library = Library('Small Library')
json_to_object(library)
while True:
    print("========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Add Member")
    print("4. Remove Member")
    print("5. Search Book")
    print("6. Search Member")
    print("7. Issue Book")
    print("8. Return Book")
    print("9. View all Books")
    print("10. View all Members")
    print("0. Exit")
    try:
        choice = int(input(">>>>>"))
    except ValueError as e:
        print("Enter a nuber")
        continue
    if choice == 1:
        try:
            real_id = int(input("Enter book id : \n"))
            real_title = input("Enter book title : \n")
            real_author = input("Enter book author : \n")
            real_price = float(input("Enter book price : \n"))
            library.add_book(book_id = real_id , book_title = real_title , book_author = real_author , book_price = real_price)
        except ValueError as e:
            print(f"Error in ADDING BOOK : {e}\nBack to Menu..")
    elif choice == 2:
        try:
            real_id = int(input("Enter book id : \n"))
            library.remove_book( real_id )
        except ValueError as e:
            print(f"Error in REMOVING BOOK : {e}\nBack to Menu..\n\n")
    elif choice == 3:
        try:
            real_id = int(input("Enter member id : \n"))
            real_name = input("Enter member name : \n")
            real_email = input("Enter member email : \n")
            real_phone = input("Enter member phone : \n")
            library.add_member( real_id , real_name ,  real_email , real_phone)
        except ValueError as e:
            print(f"Error in ADDING MEMBER : {e}\nBack to Menu..")
    elif choice == 4:
        try:
            real_id = int(input("Enter member id : \n"))
            library.remove_member( real_id )
        except ValueError as e:
            print(f"Error in REMOVING MEMBER : {e}\nBack to Menu..")
    elif choice == 5:
        try:
            real_id = int(input("Enter book id : \n"))
            book = library.find_book(real_id)
            print(book)
        except ValueError as e:
            print(f"Error in FINDING BOOK : {e}\nBack to Menu..")
    elif choice == 6:
        try:
            real_id = int(input("Enter member id : \n"))
            member = library.find_member(real_id)
            print(member)
        except ValueError as e:
            print(f"Error in FINDING MEMBER : {e}\nBack to Menu..")
    elif choice == 7:
        try:
            book_id = int(input("Enter book id : \n"))
            member_id = int(input("Enter member id : \n"))
            library.issue_book(member_id = member_id, book_id = book_id)
        except ValueError as e:
            print(f"Error in ISSUING BOOK : {e}\nBack to Menu..")
    elif choice == 8:
        try:
            book_id = int(input("Enter book id : \n"))
            member_id = int(input("Enter member id : \n"))
            library.return_book(member_id = member_id , book_id = book_id)
        except ValueError as e:
            print(f"Error in RETURNING BOOK : {e}\nBack to Menu..")
    elif choice == 9:
        print(library.book_list)
    elif choice == 10:
        print(library.member_list)
    elif choice == 0:
        convert_to_Json(library)
        break
    else:
        print("!!!!___INVALID CHOICE ___!!!!!")

