import pytest

def add(a,b,c=0):
    return a+b+c

def test_addition():
    assert add(4,4)==8
    
def multiplication(a,b):
    return a*b

def test_multi():
    assert multiplication(2,3)==6

def divide(a,b):
    return a/b

def test_divide():
    with pytest.raises(ZeroDivisionError):
        divide(10,0)   