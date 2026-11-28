import json

"""
RecommenderEngine.py

This module contains the core recommendation algorithms.
You must implement the three functions: averages, similarities, and recommendations.
"""

def averages(items, ratings):
    """
    Calculates the average rating for each item.
    
    In calculating averages, do not count raters who give a value of 0
    (meaning "not rated"). If there are no ratings for an item, its
    average should be 0.
    
    Parameters:
        items: A list of strings (item names)
        ratings: A dictionary mapping rater names (strings) to lists of 
                 integer ratings
    
    Returns:
        A list of tuples (item_name, average_rating) sorted by average
        rating in descending order. Ties are sorted alphabetically by
        item name.
    
    Example:
        [('DivinityCafe', 4.0), ('TheCommons', 3.0), ('Tandoor', 2.43), ...]
    """
    # TODO: Implement this function
    averages_list = []
    for item in items:
        divisor = 0
        total = 0
        for element in list(ratings.values()):
            total += element[items.index(item)]
            if element[items.index(item)] != 0:
                divisor += 1
        if divisor != 0:
            averages_list.append((item.strip(), total / divisor))
        else:
            averages_list.append((item.strip(), 0))
    averages_list.sort(key = lambda tuple: tuple[1], reverse = True)
    return averages_list
                

def similarities(name, ratings):
    """
    Calculates how similar the rater called 'name' is to each other rater,
    using the dot product of their rating lists.
    
    The dot product of two lists [a1, a2, ..., an] and [b1, b2, ..., bn]
    is: a1*b1 + a2*b2 + ... + an*bn
    
    A higher dot product means more similar preferences.
    Do NOT compare the rater to themselves.
    
    Parameters:
        name: A string (the name of the rater to compare others to)
        ratings: A dictionary mapping rater names to lists of integer ratings
    
    Returns:
        A list of tuples (rater_name, similarity_score) sorted by similarity
        score in descending order. Ties are sorted alphabetically by name.
        
        The list should have one fewer element than the number of raters
        (since we don't include name compared to themselves).
    
    Example:
        [('Wei', 1), ('Sly one', -1), ('Melanie', -2), ...]
    """
    # TODO: Implement this function
    tuples = []
    for rater in list(ratings.items()):
        if rater[0] != name:
            total = 0
            for i, element in enumerate(rater[1]):
                total += element * ratings[name][i]
            tuples.append((rater[0], total))
    tuples.sort(key = lambda tuple: tuple[1], reverse = True)
    return tuples

def recommendations(name, items, ratings, numUsers):
    """
    Calculates weighted average ratings and makes recommendations.
    
    Uses the similarity scores as weights: more similar users have more
    influence on the recommendations.
    
    Process:
    1. Call similarities() to get similarity scores
    2. Keep only the top numUsers most similar raters
    3. For each of those raters, multiply their ratings by their similarity score
    4. Call averages() on these weighted ratings to get final recommendations
    
    Parameters:
        name: A string (the rater to make recommendations for)
        items: A list of strings (item names)
        ratings: A dictionary mapping rater names to lists of integer ratings
        numUsers: An integer (number of similar users to consider)
    
    Returns:
        A list of tuples (item_name, weighted_average) sorted by weighted
        average in descending order. Ties are sorted alphabetically.
    
    Example:
        [('Tandoor', 149.5), ('TheCommons', 128.0), ...]
    """
    # TODO: Implement this function
    similarities_list = similarities(name, ratings)
    top_users = similarities_list[:numUsers]
    weighted_ratings_dictionary = {}
    for user in top_users:
        weighted_ratings = [element * user[1] for element in ratings[user[0]]]
        weighted_ratings_dictionary[user] = weighted_ratings
    weighted_averages = averages(items, weighted_ratings_dictionary)
    return weighted_averages





#