import pytest

from fizzbuzz import fizzbuzz
'''
def test_returns_number_as_text():
    assert fizzbuzz(1) == "1"
def test_returns_another_number_as_text():
    assert fizzbuzz(2) == "2"
def test_returns_fizz_for_multiple_of_3():
    assert fizzbuzz(3) == "Fizz"
def test_returns_buzz_for_multiple_of_5():
    assert fizzbuzz(5) == "Buzz"
def test_returns_fizzbuzz_for_multiple_of_15():
    assert fizzbuzz(15) == "FizzBuzz"
'''
@pytest.mark.parametrize("number,expected", [
    (1, "1"), (2, "2"),
    (3, "Fizz"), (4, "4"), (5, "Buzz"),
    (6, "Fizz"), (15, "FizzBuzz"), (30, "FizzBuzz")
])
def test_returns_fizz_for_multiple_of_five(number, expected):
    assert fizzbuzz(number) == expected