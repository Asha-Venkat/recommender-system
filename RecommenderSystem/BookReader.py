"""
BookReader.py

This module reads book rating data from data/books.txt.
You must implement the getdata() function.

File format (all ratings for one student on one line):
    studentID,title,rating,title,rating,title,rating,...
    
Example:
    student1001,Harry Potter,5,Watership Down,0,1984,3,...
    student1002,Harry Potter,5,Watership Down,5,1984,1,...
    
Note: Every line has the same titles in the same order.
"""


def getdata():
    """
    Reads book data from data/books.txt.
    
    IMPORTANT: Only go through the file once. Do not use f.seek(0) or
    read the file multiple times.
    
    Returns:
        A tuple (items, ratings) where:
        - items is a list of book titles (in the order they appear in the file)
        - ratings is a dictionary mapping student IDs to lists of integer ratings
        
        For every key in ratings, the value ratings[key][k] is the rating
        for the book at items[k].
    """
    # TODO: Implement this function
    file = open("data/books.txt")
    items = []
    ratings = {}
    marker = 0
    for line in file:
        marker += 1
        line_list = line.split(",")
        count = 0
        ratings[line_list[0]] = []
        for element in line_list:
            count += 1
            if count > 1:
                if count % 2 == 0 and marker == 1:
                    items.append(element)
                elif count % 2 != 0:
                    ratings[line_list[0]].append(int(element.strip()))
    file.close()
    return (items, ratings)

# For testing this module
if __name__ == "__main__":
    items, ratings = getdata()
    
    print("Books (in file order):")
    for i, book in enumerate(items):
        print(f"  [{i}] {book}")
    print()
    
    print("Sample ratings:")
    for name in list(ratings.keys())[:3]:
        print(f"  {name}: {ratings[name]}")
    print()
    
    print(f"Total books: {len(items)}")
    print(f"Total raters: {len(ratings)}")