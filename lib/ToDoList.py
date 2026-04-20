def ifToDoIsInList(list):
    if list == []:
        raise ValueError("List is empty")
    search = "#TODO"
    for item in list:
        if search.lower() in item.lower():
            return True
        else:
            return False
