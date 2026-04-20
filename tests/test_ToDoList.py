import pytest
from lib.ToDoList import *

def test_if_to_do_is_included_in_list():
    ifToDoInList(["#TODO wash car", "Take shower", "#TODO Eat dinner"])
    assert ifToDoInList == "True"
    assert ifToDoInList == "False"
    assert ifToDoInList == "True"

    lowercare #todo