import pytest
from lib.ToDoList import *

def test_if_to_do_is_included_in_list():
    result = ifToDoInList(["#TODO wash car", "Take shower", "#TODO Eat dinner"])
    assert result == True
    False
    True

def test_if_single_item_is_true():
    result = ifToDoInList(["#TODO wash car"])
    assert result == True

def test_if_single_item_end_of_list_is_true():
    result = ifToDoInList(["wash car #TODO"])
    assert result == True
    
def test_if_single_item_is_false():
    result = ifToDoInList(["Take shower"])
    assert result == False

def test_lowercase_to_do():
    result = ifToDoInList(["#todo wash car", "Take shower", "#TODO Eat dinner"])
    assert result == True
    False
    True

def test_empty_list():
    with pytest.raises(ValueError) as e:
        ifToDoInList([])
    error_message = str(e.value)
    assert error_message == "List is empty"
