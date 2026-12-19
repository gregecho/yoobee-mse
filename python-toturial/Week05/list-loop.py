def loop_squares():
    numbers = [1, 2, 3]
    squares = []

    for n in numbers:
        squares.append(n ** 2)
        print(f"After n={n}, the squares is {squares}")
        
    print(f"Final result of squares: {squares}")

def comprehension_squares():
    numbers = [1, 2, 3]
    squares = [
        n ** 2 
        for n in numbers
        if n % 2]
    print(squares)
    
comprehension_squares()

def comprehension_squares_odd():
    numbers = [2,3,4,5,6]
    odd_squares = [
        n ** 2 
        for n in numbers
        if n % 2 != 0]
    print(odd_squares)

comprehension_squares_odd()

def key_value_pairs():
    names = ["Mia", "Alice", "Leo"]
    lengths = {name: len(name) for name in names}
    
    print(lengths)
    
key_value_pairs()

def filter_dictionary():
    scores = [45, 72, 60]
    passing = {score: "Pass"
               for score in scores
               if score > 50}
    print(passing)
    
filter_dictionary()

def build_dic_from_two_lists():
    names = ["Mia", "Leo"]
    scores = [72, 60]
    
    grades = {
        name: score
        for name, score in zip(names, scores)
    }
    print(grades)

build_dic_from_two_lists()

def merge_dict_with_two_asterisks():
    defaults = {"mode": "live", "retries":2}
    override = {"mode": "test"}
    
    config = {**defaults, **override}
    print(config)
    
merge_dict_with_two_asterisks()

# ** means copy the values to new dictionary
def merge_scores_keep_passes():
    scores = {"Mia": 48, "Leo":71}
    updates = {"Mia": 56, "Ana":45}
    
    merged_scores = {**scores, **updates}
    passes = {name:score 
              for name,score in merged_scores.items()
              if score >= 50}
    print(passes)

merge_scores_keep_passes()


# Use _ for a value you do not need
def underscore_unused():
    record = ("Mia", "Auckland", 20)
    name, _, score = record
    print(f"{name}: {score}")

underscore_unused()

import random
def random_number_1_5():
    for _ in range(3):
        print(random.randint(1, 5))

random_number_1_5()

def enumerate_example():
    names = ["Mia", "Leo"]
    
    for index, name in enumerate(names):
        print(f"Index is {index}, name is {name}")
enumerate_example()

def zip_example():
    names = ["Mia", "Leo"]
    scores = [72, 60]
    
    print(list(zip(names, scores)))
    
    for name, score in zip(names, scores):
        print(name, score)
        
zip_example()

def zip_example_01():
    names = ["Mia", "Leo"]
    scores = [72]
    
    print(list(zip(names, scores)))
    
    for name, score in zip(names, scores):
        print(name, score)
        
zip_example_01()

def zip_and_unpack_example_01():
    pairs = [("Mia", 72), ("Leo",60)]
    
    names, scores = zip(*pairs)
    print(names)
    print(scores)
        
zip_and_unpack_example_01()

def zip_practice():
    names = ["Mia", "Leo", "Ana"]
    scores = [72, 85]
    addresses = ["Auckland", "Wellington"]
    
    pairs = list(zip(names, scores, addresses))
    for index, (name, score, address) in enumerate(pairs, start=1):
        print(f"Index{index}: {name} {score} {address}")
        
zip_practice()

def sort_by_index():
    rows = [("Leo", 60), ("Mia", 72), ("Ana", 80)]

    ranked = sorted(
        rows,
        key=lambda row: row[1],
        reverse=True
    )

    print(ranked)
    
sort_by_index()

def sort_filter_lambda():
    results = [("Mia", 48), ("Leo", 71),("Ana", 56)]
    passed = filter(lambda row: row[1] >= 50, results)
    ranked = sorted(passed, key= lambda row: row[1], reverse=True)
    print(ranked)
sort_filter_lambda()

# A function created in a loop can use a default argument to remember that iteration's value
def lambda_iteration():
    actions = []
    for n in range(3):
        actions.append(lambda n=n: n) # Output [0,1,2]
        #actions.append(lambda n: n) # This will output [2,2,2]

    print([fn() for fn in actions])

lambda_iteration()

# A generator yields one result at a time and pauses until another result is requested
def count_up_to(limit):
    for number in range(1, limit + 1):
        yield number

counter = count_up_to(5)
print(next(counter))  # 1
print(next(counter))  # 2
print(next(counter))  # 3

print("--------------------")

def count_forever():
    number = 1
    while True:
        yield number
        number += 1

counter = count_forever()
for _ in range(3):
    print(next(counter))
    
from sys import getsizeof
def list_vs_generator():
    values = [n for n in range(10_000)]
    stream = (n for n in range(10_000))

    print(getsizeof(values), getsizeof(stream))
    print(sum(values), sum(stream))
    # 49995000 49995000
list_vs_generator()

def align_value_format():
    pairs = [("Mia", 72), ("Leo",60)]
    for name,score in pairs:
        print(f"{name:<8}{score:>4}")
align_value_format()

def format_price_example():
    name = "Tea"
    price = 4.5
    discount = 0.2
    print(f"{name} | ${price:.2f} | {discount:.0%}")
    
format_price_example()

def rank_students():
    names = ["Mia", "Leo", "Ana", "Tui"]
    scores = [72, 45, 80, 50]
    pairs = zip(names, scores)
    passed_ranked = sorted(filter(lambda n:n[1]>=50, pairs), key=lambda n:n[1], reverse=True)
    for rank, (name, score) in enumerate(passed_ranked, start=1):
        print(f"{rank}. {name}: {score}")
rank_students()
