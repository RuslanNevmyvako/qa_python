import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_genre, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    @pytest.mark.parametrize("book_name", [
        "Война и мир",
        "А" * 40,  # максимальная длина
        "Мастер и Маргарита"
    ])
    def test_add_new_book_valid_name_success(self, book_name):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        assert book_name in collector.get_books_genre()
        assert collector.get_book_genre(book_name) == ''

    @pytest.mark.parametrize("invalid_name", [
        "",  # пустая строка
        "А" * 41,  # больше 40 символов
        "  "  # пробелы
    ])
    def test_add_new_book_invalid_name_not_added(self, invalid_name):
        collector = BooksCollector()
        collector.add_new_book(invalid_name)
        assert invalid_name not in collector.get_books_genre()

    @pytest.mark.parametrize("genre", ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_valid_genre_success(self, genre):
        collector = BooksCollector()
        book_name = "Тестовая книга"
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert collector.get_book_genre(book_name) == genre

    def test_get_book_genre_returns_genre_for_existing_book(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')
        
        assert collector.get_book_genre('Гарри Поттер') == 'Фантастика'

    def test_get_book_genre_returns_none_for_nonexistent_book(self):
        collector = BooksCollector()
        
        assert collector.get_book_genre('Несуществующая книга') is None
    
    @pytest.mark.parametrize("genre, expected_books", [
        ('Фантастика', ['Фантастическая книга']),
        ('Ужасы', ['Страшная книга']),
        ('Детективы', []),
        ('Несуществующий жанр', [])
    ])
    def test_get_books_with_specific_genre(self, genre, expected_books):
        collector = BooksCollector()
        collector.add_new_book('Фантастическая книга')
        collector.set_book_genre('Фантастическая книга', 'Фантастика')
        collector.add_new_book('Страшная книга')
        collector.set_book_genre('Страшная книга', 'Ужасы')
        
        assert collector.get_books_with_specific_genre(genre) == expected_books

    def test_get_books_genre_returns_correct_dict(self):
        collector = BooksCollector()
        collector.add_new_book('Книга1')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга1', 'Комедии')
        
        expected_dict = {'Книга1': 'Комедии', 'Книга2': ''}
        assert collector.get_books_genre() == expected_dict

    @pytest.mark.parametrize("book_genre, expected_in_children", [
        ('Мультфильмы', True),
        ('Комедии', True),
        ('Фантастика', True),
        ('Ужасы', False),
        ('Детективы', False)
    ])
    def test_get_books_for_children_filter_by_age_rating(self, book_genre, expected_in_children):
        collector = BooksCollector()
        book_name = f"Детская книга {book_genre}"
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, book_genre)
        
        assert (book_name in collector.get_books_for_children()) == expected_in_children

    @pytest.mark.parametrize("book_name", ['Любимая книга', 'Еще одна книга'])
    def test_add_book_in_favorites_success(self, book_name):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        assert book_name in collector.get_list_of_favorites_books()
    
    def test_add_book_in_favorites_duplicate_not_added(self):
        collector = BooksCollector()
        book_name = "Уникальная книга"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        collector.add_book_in_favorites(book_name)
        assert collector.get_list_of_favorites_books().count(book_name) == 1
    
    def test_delete_book_from_favorites_success(self):
        collector = BooksCollector()
        book_name = "Книга для удаления"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        collector.delete_book_from_favorites(book_name)
        assert book_name not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_returns_correct_list(self):
        collector = BooksCollector()
        books = ["Книга1", "Книга2", "Книга3"]
        
        for book in books:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)
        
        favorites = collector.get_list_of_favorites_books()
        assert len(favorites) == 3
        assert favorites == books