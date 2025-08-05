# Creating sets
# set1 = {1, 2, 3}  # Using curly braces
# set2 = set([4, 5, 6])  # Using the set() constructor with a list
# empty_set = set()  # Creates an empty set (not {}====> creates an empty dictionary, not a set. Use set() for an empty set.
# # Using the set() constructor
# another_set = set([1, 2, 2, 3])
# print(another_set)  # Output: {1, 2, 3}
# set1 = {10, 20, 30}
# print(20 in set1)  # Output: True
# print(40 not in set1)#Output: True
# my_set = {1, 2, 3}
# my_set.add(4)
# print(my_set)  # Output: {1, 2, 3, 4}
# my_set.update([5, 6, 7])
# print(my_set)  # Output: {1, 2, 3, 4, 5, 6, 7}
# my_set.remove(7)
# print(my_set)  
# my_set.discard(7)
# print(my_set)  
# my_set.remove(7)
# print(my_set)  
# my_set = {1, 2, 3}
# my_set.remove(2)  # Removes 2
# print(my_set)  # Output: {1, 3}
# my_set.discard(5)  # Does nothing (5 is not in the set)
# print(my_set)  # Output: {1, 3}
# my_set = {1, 2, 3}
# print(my_set.pop())  # Removes a random element
# print(my_set)
# my_set.clear()
# print(my_set)  # Output: set()
# set1 = {1, 2, 3}
# set2 = {3, 4, 5}
# print(set1 | set2)  # Output: {1, 2, 3, 4, 5}
# print(set1.union(set2))  # Output: {1, 2, 3, 4, 5}
# print(set1 & set2)  # Output: {3}
# print(set1.intersection(set2))# Output: {3}
# set1 = {1, 2, 3}
# set2 = {3, 4, 5}
# print(set1 - set2)  # Output: {1, 2}
# print(set1.difference(set2))  # Output: {1, 2}
# print(set2-set1)
# print(set2.difference(set1))
# set1 = {1, 2, 3, 4}
# set2 = {3, 4, 5, 6}

# # Symmetric Difference
# result = set1 ^ set2
# print(result)  # Output: {1, 2, 5, 6}
# nums = [1, 2, 2, 3, 4, 4, 5]
# unique_nums = set(nums)
# print(unique_nums)  # Output: {1, 2, 3, 4}
# list1 = {1, 2, 3}
# list2 = {2, 3, 4}

# print(list1 & list2)  # Common: {2, 3}
# print(list1 - list2)  # Unique to list1: {1}
# print(list1 | list2)  # All items: {1, 2, 3, 4}

a = {11, 13, 'cat'}

print(a)
a.add(12)
print(a)