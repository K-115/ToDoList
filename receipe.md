# {{PROBLEM}} Function Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._

As a user
So that I can find my tasks among all my notes
I want to check if a line from my notes includes the string `#TODO`.


## 2. Design the Function Signature

_Include the name of the function, its parameters, return value, and side effects._

```python
# EXAMPLE

def ifToDoInList(list):
    """

    Parameters: list of tasks

    Returns: true or false

    Side effects: will need to use .lower()
    """


## 3. Create Examples as Tests

#_Make a list of examples of what the function will take and return._

def test_if_to_do_is_included_in_list():
    ifToDoInList(["#TODO wash car", "Take shower", "#TODO Eat dinner"])
    assert ifToDoInList == "True"
    assert ifToDoInList == "False"
    assert ifToDoInList == "True"

#python
# EXAMPLE

"""
Given an empty string
It returns an empty list
"""
extract_uppercase("") => []

"""
Given a None value
It throws an error
"""
extract_uppercase(None) throws an error
```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

from lib.extract_uppercase import *

"""
Given a lower and an uppercase word
It returns a list with the uppercase word
"""
def test_extract_uppercase_with_upper_then_lower():
    result = extract_uppercase("hello WORLD")
    assert result == ["WORLD"]
```

Ensure all test function names are unique, otherwise pytest will ignore them!


