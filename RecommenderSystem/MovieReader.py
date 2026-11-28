"""
MovieReader.py

This module reads movie rating data from data/movies.txt.
You must implement the getdata() function.

File format (one rating per line):
    studentID,Movie,Rating
    
Example:
    student1367,Star Trek Beyond,3
    student1367,Rogue One,3
    student1460,The Dark Knight,5
"""


def getdata():
    """
    Reads movie data from data/movies.txt.
    
    IMPORTANT: Only go through the file once. Do not use f.seek(0) or
    read the file multiple times.
    
    Returns:
        A tuple (items, ratings) where:
        - items is a list of movie titles in ALPHABETICAL order
        - ratings is a dictionary mapping student IDs to lists of integer ratings
        
        For every key in ratings, the value ratings[key][k] is the rating
        for the movie at items[k]. If a student hasn't rated a movie,
        their rating for that movie should be 0.
    """
    # TODO: Implement this function
    file = open("data/movies.txt")
    items = []
    students = []
    for line in file:
        line_list = line.split(",")
        if not line_list[1] in items:
            items.append(line_list[1])
        students.append((line_list[0], line_list[1], line_list[2].strip()))
    file.close()
    items.sort()
    ratings = {}
    for student in students:
        if not student[0] in list(ratings.keys()):
            ratings[student[0]] = [0 for i in range(len(items))]
        ratings[student[0]][items.index(student[1])] = int(student[2])
    return((items, ratings))
    


# For testing this module
if __name__ == "__main__":
    items, ratings = getdata()
    
    print("Movies (alphabetical order):")
    for i, movie in enumerate(items):
        print(f"  [{i}] {movie}")
    print()
    
    print("Sample ratings:")
    for name in list(ratings.keys())[:3]:
        print(f"  {name}: {ratings[name]}")
    print()
    
    print(f"Total movies: {len(items)}")
    print(f"Total raters: {len(ratings)}")