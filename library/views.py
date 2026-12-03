from .models import Author, Book


def show_books():
    books = Book.objects.all()

    for book in books:
        print("სათაური:", book.title)
        print("ავტორი:", book.author.name)

        for genre in book.genres.all():
            print("ჟანრი:", genre.name)


def show_books_optimized():
    books = Book.objects.select_related(
        'author'
    ).prefetch_related(
        'genres'
    )

    for book in books:
        print("სათაური:", book.title)
        print("ავტორი:", book.author.name)

        for genre in book.genres.all():
            print("ჟანრი:", genre.name)


def show_author_books():
    author = Author.objects.get(name="ილია ჭავჭავაძე")

    books = author.books.all()

    for book in books:
        print(book.title)