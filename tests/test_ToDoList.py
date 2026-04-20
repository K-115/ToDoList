import pytest
from lib.ToDoList import *

def test_ifToDoIsIncludedInList():
    result = ifToDoIsInList(["#TODO wash the dishes", "wash car", "#todo walk the dog"])
    assert result == True
    False
    True

def test_ifSingleItemIsTrue():
    result = ifToDoIsInList(["#TODO wash the dishes"])
    assert result == True

def test_ifTODOIsAtTheEnd():
    result = ifToDoIsInList(["wash the dishes #TODO"])
    assert result == True

def test_ifSingleItemIsFalse():
    result = ifToDoIsInList(["wash the dishes"])
    assert result == False

def test_emptyList():
    with pytest.raises(ValueError) as e:
        ifToDoIsInList([])
    error_message = str(e.value)
    assert error_message == "List is empty"