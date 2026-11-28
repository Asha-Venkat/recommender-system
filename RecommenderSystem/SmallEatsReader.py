"""
SmallEatsReader.py

This module reads a small dataset of eatery ratings for testing
the RecommenderEngine functions. Use this to verify your
averages, similarities, and recommendations functions work correctly.

Usage:
    import SmallEatsReader
    items, ratings = SmallEatsReader.getdata()
"""

import json


def getdata():
    """
    Reads eatery data from eateries.txt and food.json.
    
    Returns:
        A tuple (items, ratings) where:
        - items is a list of eatery names (strings)
        - ratings is a dictionary mapping rater names to lists of integer ratings
        
        The rating at ratings[name][k] corresponds to the eatery at items[k].
    """
    # Read the list of eateries
    items = []
    with open("data/eateries.txt", "r") as f:
        for line in f:
            line = line.strip()
            if line:
                items.append(line)
    
    # Read the ratings dictionary
    with open("data/food.json", "r") as f:
        ratings = json.load(f)
    
    return (items, ratings)


# For testing this module directly
if __name__ == "__main__":
    items, ratings = getdata()
    
    print("Items (eateries):")
    print(items)
    print()
    
    print("Ratings:")
    for name, scores in ratings.items():
        print(f"  {name}: {scores}")
    print()
    
    print(f"Number of eateries: {len(items)}")
    print(f"Number of raters: {len(ratings)}")