"""
RecommenderMaker.py

This module combines everything to make final recommendations.
You must implement the makerecs function.
"""

import RecommenderEngine


def makerecs(name, items, ratings, numUsers, top):
    """
    Makes recommendations and separates items the user has/hasn't rated.
    
    This function calls RecommenderEngine.recommendations to get weighted
    averages, then separates the results into:
    1. Items the user HAS rated (their rating is non-zero)
    2. Items the user has NOT rated (these are the true recommendations)
    
    Both lists should be limited to the top 'top' items.
    
    Parameters:
        name: A string (the rater to make recommendations for)
        items: A list of strings (item names)
        ratings: A dictionary mapping rater names to lists of integer ratings
        numUsers: An integer (number of similar users to use)
        top: An integer (number of items to include in each list)
    
    Returns:
        A tuple of two lists:
        - First list: top items that 'name' HAS rated, sorted by weighted average
        - Second list: top items that 'name' has NOT rated (recommendations)
        
        Each list contains tuples of (item_name, weighted_average).
    """
    # TODO: Implement this function
    rated = RecommenderEngine.recommendations(name, items, ratings, numUsers)
    recommendations = []
    for i, rating in enumerate(ratings[name]):
        if rating == 0:
            for item in rated:
                if item[0] == items[i]:
                    recommendations.append(item)
                    rated.remove(item)
    recommendations = recommendations[:top]
    recommendations.sort(key = lambda tuple: tuple[1], reverse = True)
    rated = rated[:top]
    return (rated, recommendations)

# For testing this module
if __name__ == "__main__":
    # Example test using SmallEatsReader
    import SmallEatsReader
    
    items, ratings = SmallEatsReader.getdata()
    
    name = "Sarah Lee"
    numUsers = 3
    top = 3
    
    rated, recommended = makerecs(name, items, ratings, numUsers, top)
    
    print(f"Top {top} items {name} has rated:")
    for item, score in rated:
        print(f"  {item}: {score:.2f}")
    print()
    
    print(f"Top {top} recommendations for {name}:")
    for item, score in recommended:
        print(f"  {item}: {score:.2f}")