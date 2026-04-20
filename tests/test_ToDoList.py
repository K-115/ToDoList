import pytest
from lib.ToDoList import *

def test_if_to_do_is_included_in_list():
    ifToDoInList(["#TODO wash car", "Take shower", "#TODO Eat dinner"])
    assert ifToDoInList == "True"
    assert ifToDoInList == "False"
    assert ifToDoInList == "True"

def test_if_single_item_is_true():
    ifToDoInList(["#TODO wash car"])
    assert ifToDoInList == "True"

def test_if_single_item_end_of_list_is_true():
    ifToDoInList(["wash car #TODO"])
    assert ifToDoInList == "True"
    
def test_if_single_item_is_false():
    ifToDoInList(["Take shower"])
    assert ifToDoInList == "False"

def test_lowercase_to_do():
    def test_if_to_do_is_included_in_list():
    ifToDoInList(["#todo wash car", "Take shower", "#TODO Eat dinner"])
    assert ifToDoInList == "True"
    assert ifToDoInList == "False"
    assert ifToDoInList == "True"

def test_empty_list():
    with pytest.raises(Exception) as e:
        ifToDoList([])
        error_message = str(e.value)
    assert error_message == "List is empty"