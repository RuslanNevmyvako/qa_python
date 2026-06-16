# qa_python
Тесты, которые удалось реализовать:
1. test_add_new_book_valid_name_success - Добавление книги с валидным названием (обычное название, макс. длина 40 символов)
2. test_add_new_book_invalid_name_not_added -  Невозможность добавить книгу с невалидным названием (пустая строка, >40 символов, пробелы)
3. test_set_book_genre_valid_genre_success Тест для set_book_genre и get_book_genre - Установка валидного жанра для существующей книги (все 5 жанров)
4. test_get_book_genre_returns_genre_for_existing_book - Позитивный тест: получение жанра существующей книги
5. test_get_book_genre_returns_none_for_nonexistent_book - Негативный тест: запрос жанра у несуществующей книги
6. test_get_books_with_specific_genre - Поиск книг по жанру: существующий жанр с книгами, существующий жанр без книг, несуществующий жанр
7. test_get_books_genre_returns_correct_dict - Возврат правильного словаря books_genre с книгами и их жанрами
8. test_get_books_for_children_filter_by_age_rating - Исключение книг с возрастным рейтингом (жанры 'Ужасы' и 'Детективы')
9. test_add_book_in_favorites_success - Добавление существующей книги в избранное
10. test_add_book_in_favorites_duplicate_not_added - Запрет на повторное добавление одной книги в избранное
11. test_delete_book_from_favorites_success - Удаление книги из избранного
12. test_get_list_of_favorites_books_returns_correct_list -  Возврат правильного списка избранных книг