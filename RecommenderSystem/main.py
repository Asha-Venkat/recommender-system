import time

valid = True
print("Instructions:\nWhen you're prompted for a rating for something, rate it from -5 to 5. 0 means that you're not rating it.\nIf you've done this before for a certain thing, you are not editing your ratings for that. You're adding new ones. If the name is taken, you must create a new one.\nIf enough people use this and answer honestly, this can create a decent recommendation system for the items that we have on here.\nThank you for using my recommender system.\n")
time.sleep(3)
name = input("What is your name? ")
to_rate = input("Do you want recommendations for books, movies, or restaurants? ")
if "book" in to_rate.lower():
    with open("data/books.txt", "r") as data:
        file = data.read()
    import BookReader
    found = False
    for line in file:
        line = line.split(",")
        if line[0] == name:
            found = True
    with open("data/books.txt", "a") as file:
        if not found:
            items, ratings = BookReader.getdata()
            file.write(f"\n{name},")
            non_zero_rating = False
            for item in items:
                integer = False
                rating = 6
                while not integer or rating < -5 or rating > 5:
                    try:
                        rating = int(input(f"What is your rating for {item}? "))
                        if rating < -5 or rating > 5:
                            print("This is out of the rating range.")
                        integer = rating % 1 == 0
                    except ValueError:
                        print("That is not an integer.")
                if rating != 0:
                    non_zero_rating = True
                file.write(f"{item},{rating}")
                if items.index(item) != len(items) - 1:
                    file.write(",")
    items, ratings = BookReader.getdata()
elif "movie" in to_rate.lower():
    with open("data/movies.txt", "r") as data:
        file = data.read()
    import MovieReader
    found = False
    for line in file:
        line = line.split(",")
        if line[0] == name:
            found = True
    with open("data/movies.txt", "a") as file:
        if not found:
            non_zero_rating = False
            items, ratings = MovieReader.getdata()
            for item in items:
                integer = False
                rating = 6
                while not integer or rating < -5 or rating > 5:
                    try:
                        rating = int(input(f"What is your rating for {item}? "))
                        if rating < -5 or rating > 5:
                            print("This is out of the rating range.")
                        integer = rating % 1 == 0
                    except ValueError:
                        print("That is not an integer.")
                if rating != 0:
                    non_zero_rating = True
                    file.write(f"\n{name},{item},{rating}")
    items, ratings = MovieReader.getdata()
elif "restaurant" in to_rate.lower() or "food" in to_rate.lower() or "eater" in to_rate.lower():
    import json
    import SmallEatsReader
    with open("data/food.json", "r") as file:
        data = json.load(file)
    found = False
    for item in list(data.keys()):
        if item == name:
            found = True
    if not found:
        non_zero_rating = False
        items, ratings = SmallEatsReader.getdata()
        # Work on this:
        data[name] = []
        for item in items:
            integer = False
            rating = 6
            while not integer or rating < -5 or rating > 5:
                try:
                    data[name].append(int(input(f"What is your rating for {item}? ")))
                    if rating < -5 or rating > 5:
                        print("This is out of the rating range.")
                    integer = rating % 1 == 0
                except ValueError:
                    print("That is not an integer.")
        for item in data[name]:
            if item != 0:
                non_zero_rating = True
        with open("data/food.json", "w") as file:
            json.dump(data, file)
    items, ratings = SmallEatsReader.getdata()
else:
    valid = False
    
if valid and not found:
    print()
    import RecommenderMaker
    if non_zero_rating:
        import RecommenderMaker
        rated, recommended = RecommenderMaker.makerecs(name, items, ratings, len(items), 3)
    else:
        import RecommenderEngine
        rated, recommended = ([], RecommenderEngine.averages(items, ratings)[:3])
    print(f"Top 3 items {name} has rated:")
    for item, score in rated:
        print(f"  {item}: {score:.2f}")
    print()
    print(f"Top 3 recommendations for {name}:")
    for item, score in recommended:
        print(f"  {item}: {score:.2f}")
elif found:
    print("That name is taken.")
else:
    print("That is an invalid choice.")
    
print()
print("Highest rated books:")
import BookReader
import RecommenderEngine
items, ratings = BookReader.getdata()
highest = RecommenderEngine.averages(items, ratings)[:3]
for element in highest:
    print(f"    {element[0]}: {round(element[1], 2)}")
print()
print("Highest rated movies:")
import MovieReader
import RecommenderEngine
items, ratings = MovieReader.getdata()
highest = RecommenderEngine.averages(items, ratings)[:3]
for element in highest:
    print(f"    {element[0]}: {round(element[1], 2)}")
print()
print("Highest rated restaurants:")
import SmallEatsReader
import RecommenderEngine
items, ratings = SmallEatsReader.getdata()
highest = RecommenderEngine.averages(items, ratings)[:3]
for element in highest:
    print(f"    {element[0]}: {round(element[1], 2)}")            


















#