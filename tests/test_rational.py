"""Unit tests for rational.py.

Add your tests here: at least one for every public method of Rational.
"""
import pytest
from rational import Rational, IllegalRationalError

def test_simplest_form():
    result = Rational(3, 6)
    assert result.numerator == 1
    assert result.denominator == 2
    
def test_equal():
    x = Rational(1,3)
    y = Rational(3, 9)
    
    assert x == y

def test_string_whole():
    assert str(Rational(2, 1)) == "2"
    assert str(Rational(0, 5)) == "0"
    assert str(Rational(-4, 2)) == "-2"

def test_string_fraction():
    assert str(Rational(1, 3)) == "1/3"
    assert str(Rational(3, -4)) == "-3/4"

def test_add():
    x = Rational(1, 2)
    y = Rational(1, 4)

    result = x.add(y)

    assert result.numerator == 3
    assert result.denominator == 4
    
def test_zero_denominator():
    with pytest.raises(IllegalRationalError):
        Rational(1, 0)

def test_negative_denominator():
    result = Rational(1,-4)
    assert result.numerator == -1
    assert result.denominator == 4
    
def test_negative_fraction():
    result = Rational(2, -4)
    assert result.numerator == -1
    assert result.denominator == 2
    
def test_zero_written_with_a_denominator():
    result = Rational(0,5)
    assert result.numerator == 0
    assert result.denominator == 1
    
def test_dividing_by_zero():
    x = Rational(5,1)
    y = Rational(0,1)
    
    with pytest.raises(ZeroDivisionError):
        x.divide(y)

def test_divide_does_not_change_receiver():
    x = Rational(1, 2)
    y = Rational(1, 4)

    x.divide(y)

    assert x.numerator == 1
    assert x.denominator == 2
    assert y.numerator == 1
    assert y.denominator == 4


def test_same_numerator_different_denominator():
    x = Rational(5,6)
    y = Rational(5,7)
    
    assert x != y
    
def test_comparing_non_rational():
    x = Rational(1,2)

    assert (x == 1) is False
    assert (x == 0.5) is False
    assert (x == "1/2") is False
    assert (x == None) is False
    assert (Rational(1, 1) == 1) is False
    assert (Rational(0, 1) == 0) is False
    

def test_subtract():
    x = Rational(1,2)
    y = Rational(1,4)
    
    result = x.subtract(y)
    assert result.numerator == 1
    assert result.denominator == 4
    
def test_multiply():
    x = Rational(1,2)
    y = Rational(1,4)
    result = x.multiply(y)
    
    assert result.numerator == 1
    assert result.denominator == 8
    
def test_devide():
    x = Rational(1,2)
    y= Rational(1,4)
    
    result = x.divide(y)
    
    assert result.numerator == 2
    assert result.denominator == 1

