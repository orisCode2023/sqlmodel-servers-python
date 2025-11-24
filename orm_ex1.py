from sqlmodel import SQLModel, Session, create_engine, Field, select, func


class Book(SQLModel, table=True):
    __tablename__ = 'books'
    id : int | None = Field(primary_key=True)
    title : str = Field(max_length=200, nullable=False)
    author : str = Field(max_length=100, nullable=False)
    pages : int
    price : float


class Catagory(SQLModel, table=True):
    __tablename__ = "catagory"
    id : int | None = Field(primary_key=True)
    name : str = Field(max_length=50, unique=True)
    description : str | None 
    




DB_URL = 'mysql+pymysql://root@localhost:3306/bookstore_db'

engine = create_engine(DB_URL)

SQLModel.metadata.create_all(engine)
# print("table created")

def open_session(func):
    def inner(*args, **kwargs):
        with Session(engine) as session:
            return func(session, *args, **kwargs)
    return inner


def change_session(func):
    def inner(*args, **kwargs):
        with Session(engine) as session:
            result = func(session, *args, **kwargs)
            session.commit()
            if result:
                session.refresh(result)
                return result
    return inner


def add_book(title: str, author: str, pages: int, price: float):
    with Session (engine) as session:
        book = Book(title=title, author=author, pages=pages, price=price)
        session.add(book)
        session.commit()
        session.refresh(book)
        print(book.id)
        return book

# add_book("Narnia","e, t fu", 300, 35.6)

def show_all_books():
    try:
        with Session(engine) as session:
            books = session.exec(select(Book)).all()
            for book in books:
                print(f"ID: {book.id} | TITLE: {book.title} | AUTHOR: {book.author} | PAGES: {book.pages} | PRICE: {book.price} \n")
    except:
        print("NO BOOKS FOUND")

# show_all_books()


def get_book_by_id(book_id):
    try:
        with Session(engine) as session: 
            found = session.get(Book, book_id)
            print(found)
    except:
        print("The book was not found")
        return None
           

# get_book_by_id(31)
    

def update_price(book_id, new_price):
    try:
        with Session(engine) as session:
            book = session.get(Book, book_id)
            book.price = new_price
            session.add(book)
            session.commit()
            print("Updating price succeded")

    except:
        print("Book not found, updating failed")


# update_price(5, 70.5)            
        
def delete_book(book_id):
    with Session(engine) as session:
            book = session.exec(select(Book).where(Book.id == book_id)).first()
            session.delete(book)
            session.commit()
            print("This book was deleted")

# delete_book(2)


def count_books():
    with Session(engine) as session:
        return len(session.exec(select(Book)).all())
    

# print(count_books())

books_list = [
     Book(title="Harry Poter", author="J, K, Rolling", pages=400, price=79.90),
     Book(title="Lord Of The Rings", author="Tolkin", pages=600, price=89.90),
     Book(title="1984", author="George Orwell", pages=350, price=59.90)
] 

def add_books_from_lst(lst: Book):
    counter = 0
    for book in lst:
        add_book(book.title, book.author, book.pages, book.price)
        counter += 1
    print(counter)

# print(add_books_from_lst(books_list))


def book_exist(title: str):
    with Session(engine) as session:
        title_found = session.get(Book, title)
        return bool(title_found) 

# print(book_exist("Narnia"))

@open_session
def find_books_by_author(session: Session, author_name: str):
    author_books = session.exec(select(Book).where(Book.author == author_name)).all()
    for book in author_books:
        print(book)

# find_books_by_author("Tolkin")

@open_session
def get_cheap_books(session: Session, max_price: float):
    cheap_books = session.exec(select(Book).where(Book.price < max_price)).all()
    sorted_lst = sorted(cheap_books, key= lambda p: p.price)
    for book in sorted_lst:
        print(f"ID: {book.id} | TITLE: {book.title} | AUTHOR: {book.author} | PAGES: {book.pages} | PRICE: {book.price} \n")


# get_cheap_books(100.0)

@open_session
def get_long_books(session: Session, min_pages: float):
    long_books = session.exec(select(Book).where(Book.pages > min_pages)).all()
    sorted_lst = sorted(long_books, key= lambda p: p.pages, reverse=True)
    for book in sorted_lst:
        print(f"ID: {book.id} | TITLE: {book.title} | AUTHOR: {book.author} | PAGES: {book.pages} | PRICE: {book.price} \n")

# get_long_books(150)                               

@open_session
def search_by_keyword(session: Session, keyword: str):
    found = session.exec(select(Book).where(Book.title.contains(keyword))).all()
    return bool(found)

# print(search_by_keyword("Poter"))

@open_session
def books_in_price_range(session: Session, min_price, max_price):
    books = session.exec(select(Book).where(Book.price.between (min_price, max_price))).all()
    print(books)

# books_in_price_range(40, 80)

@open_session
def get_most_expensive_book(session: Session):
    expensive = session.exec(select(func.max(Book.price))).all()
    return expensive


@open_session
def get_most_cheap_book(session: Session):
    cheap = session.exec(select(func.min(Book.price))).all()
    return cheap
    

@open_session
def get_avg_price(session: Session):
    books = session.exec(select(func.avg(Book.price))).all()
    return books
    

# print(get_avg_price())


@open_session
def get_books_sorted_by_length(session: Session):
    sort = session.exec(select(Book.pages)).all()
    sort_new = sorted(sort, key=lambda p: p.pages, reverse=True)
    print(sort_new)

# get_books_sorted_by_length()


