num = [1, 2, 3, 4, 5]

print(max(num))

rank = {"john": 23, "emily":2, "jay":1, "gibs":89}

print(max(rank, key=rank.get))

fruits = ["apple", "banana", "cherry", "date", "grape"]

catalog1 = {num[i]: fruits[i] for i in range(len(num))}
catalog2 = dict(zip(num, fruits))

taste = {"apple": "sweet", "banana": "sweet", "cherry": "tart", "date": "sweet", "grape": "tart"}

fruits_data = {"fruits": fruits, "taste": taste}



print(catalog1)  # Output: {1: 'apple', 2: 'banana', 3: 'cherry'} 
print(catalog2)  # Output: {1: 'apple', 2: 'banana', 3: 'cherry'} 
print(taste)  # Output: {'apple': 'sweet', 'banana': 'sweet', 'cherry': 'tart'}
print(fruits_data)  # Output: {1: 'apple', 2: 'banana', 3: 'cherry'} 


print(fruits_data["fruits"][1])  # Output: 'banana'
print(fruits_data["taste"]["banana"])  # Output: 'sweet'
