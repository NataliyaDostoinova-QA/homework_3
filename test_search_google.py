from selene import browser, have
from selene.support.conditions.have import title


def test_open (size_browser):
    browser.open('https://mentorpiece.ru/textbook/')
    browser.should(have.title('Бесплатные книги по тестированию'))

def test_open_2(size_browser):
    browser.open('https://mentorpiece.ru/textbook/')
    # browser.should(have.title('Бесплатные интерактивные учебники по тестированию')) # эта строка выкенет ошибку о ненайденом элементе и мы не дойдем до assert
    actual_title = 'Бесплатные книги по тестированию'
    expected_title = 'Бесплатные интерактивные учебники по тестированию'
    assert actual_title == expected_title, 'Заголовок страницы не соответствует ожидаемому'




