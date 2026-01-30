# def test_equal_or_not_equal():
#     assert 3 == 3
#
# def test_str_content():
#     assert str(3) == '3'
#
# def test_is_instance():
#     assert isinstance('this is a string', str)
#     assert not isinstance('10', int)
#
# def test_boolean():
#     validated = True
#     assert validated is True
#     assert ('hello' == 'world') is False
#
# def test_types():
#     assert type('hello' is str)
#     assert type('World' is not int)
#
# def test_greater_than_and_less_than():
#     assert 7 > 3
#     assert 4 < 10
#
# def test_list():
#     num_list = [1, 2, 3]
#     any_list = [False, False]
#     assert 1 in num_list
#     assert 5 not in num_list
#     assert all(num_list)
#     assert not any(any_list)

import pytest

class Student:
    def __init__(self, first_name: str, last_name: str, major: str, years: int):
        self.first_name = first_name
        self.last_name = last_name
        self.major = major
        self.years = years

@pytest.fixture
def default_employe():
    return Student('Bonheur', 'Bagule', 'Electricite', 4)


def test_person_initialization(default_employe):
    assert default_employe.first_name == 'Bonheur'
    assert default_employe.last_name == 'Bagule'
    assert default_employe.major == 'Electricite'
    assert default_employe.years == 4