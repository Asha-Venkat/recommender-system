"""
TestRecommender.py

Use this module to test your RecommenderEngine functions.
The starter code prints results for you to examine.

YOUR TASK: Modify this code to VERIFY that the functions work correctly
by comparing actual output to expected output, rather than just printing
for you to eyeball.
"""

import SmallEatsReader
import RecommenderEngine


def test_averages(items, ratings):
    """
    Test the averages function.
    """
    print("=" * 50)
    print("Testing averages()")
    print("=" * 50)
    
    result = RecommenderEngine.averages(items, ratings)
    
    print("Result:")
    for item, avg in result:
        print(f"  {item}: {avg:.4f}")
    print()
    
    # TODO: Add verification code here
    # The expected output for SmallEatsReader data is:
    # [('DivinityCafe', 4.0), ('TheCommons', 3.0), 
    #  ('Tandoor', 2.4285714285714284), ('IlForno', 1.8),
    #  ('FarmStead', 1.4), ('LoopPizzaGrill', 1.0),
    #  ('TheSkillet', 0.0), ('PandaExpress', -0.2),
    #  ('McDonalds', -0.3333333333333333)]
    #
    # Modify this function to:
    # 1. Compare result to expected values
    # 2. Print "averages: PASSED" or "averages: FAILED"
    expected = [('DivinityCafe', 4.0), ('TheCommons', 3.0),  ('Tandoor', 2.4285714285714284), ('IlForno', 1.8), ('FarmStead', 1.4), ('LoopPizzaGrill', 1.0), ('TheSkillet', 0.0), ('PandaExpress', -0.2), ('McDonalds', -0.3333333333333333)]
    passed = expected == result
    if passed:
        print("averages: PASSED")
    else:
        print("averages: FAILED")


def test_similarities(ratings):
    """
    Test the similarities function.
    """
    print("=" * 50)
    print("Testing similarities()")
    print("=" * 50)
    
    name = "Sung-Hoon"
    result = RecommenderEngine.similarities(name, ratings)
    
    print(f"Similarities for {name}:")
    for rater, score in result:
        print(f"  {rater}: {score}")
    print()
    
    # TODO: Add verification code here
    # The expected output for Sung-Hoon is:
    # [('Wei', 1), ('Sly one', -1), ('Melanie', -2), ('Sarah Lee', -6),
    #  ('J J', -14), ('Harry', -24), ('Nana Grace', -29)]
    #
    # Modify this function to:
    # 1. Compare result to expected values
    # 2. Print "similarities: PASSED" or "similarities: FAILED"
    expected = [('Wei', 1), ('Sly one', -1), ('Melanie', -2), ('Sarah Lee', -6), ('J J', -14), ('Harry', -24), ('Nana Grace', -29)]
    passed = True
    if expected != result:
        passed = False
    if passed:
        print("similarities: PASSED")
    else:
        print("similarities: FAILED")


def test_recommendations(items, ratings):
    """
    Test the recommendations function.
    """
    print("=" * 50)
    print("Testing recommendations()")
    print("=" * 50)
    
    name = "Sarah Lee"
    numUsers = 3
    result = RecommenderEngine.recommendations(name, items, ratings, numUsers)
    
    print(f"Recommendations for {name} using {numUsers} similar users:")
    for item, score in result:
        print(f"  {item}: {score:.4f}")
    print()
    
    # TODO: Add verification code here
    # The expected output for Sarah Lee with numUsers=3 is:
    # [('Tandoor', 149.5), ('TheCommons', 128.0),
    #  ('DivinityCafe', 123.33333333333333), ('FarmStead', 69.5),
    #  ('TheSkillet', 66.0), ('LoopPizzaGrill', 62.0),
    #  ('IlForno', 33.0), ('McDonalds', -69.5),
    #  ('PandaExpress', -165.0)]
    #
    # Modify this function to:
    # 1. Compare result to expected values
    # 2. Print "recommendations: PASSED" or "recommendations: FAILED"
    
    expected = [('Tandoor', 149.5), ('TheCommons', 128.0), ('DivinityCafe', 123.33333333333333), ('FarmStead', 69.5), ('TheSkillet', 66.0), ('LoopPizzaGrill', 62.0), ('IlForno', 33.0), ('McDonalds', -69.5), ('PandaExpress', -165.0)]
    passed = True
    if expected != result:
        passed = False
    if passed:
        print("recommendations: PASSED")
    else:
        print("recommendations: FAILED")

def main():
    """
    Run all tests.
    """
    # Load the test data
    items, ratings = SmallEatsReader.getdata()
    
    print("Loaded test data:")
    print(f"  Items: {items}")
    print(f"  Number of raters: {len(ratings)}")
    print()
    
    # Run tests
    test_averages(items, ratings)
    test_similarities(ratings)
    test_recommendations(items, ratings)
    
    print("=" * 50)
    print("All tests complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()