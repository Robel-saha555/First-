# set problem

set = {2,1,3,4}
set.add(1)
print(set)

set = {2,1,3,4}
set.discard (5)
print(set)

set = {2,1,3,4}
set.remove(6)
print(set)

set1 = {1,2,3,4,5}
set2 = {2,4,6,8,10}
print(set1 | set2)

set1 = {1,2,3,4,5}
set2 = {2,4,6,8,10}
print(set1.union(set2))


set1 = {1,2,3,4,5}
set2 = {2,4,6,8,10}
print(set1.intersection(set2)) # ' & ' diye common ase

set1 = {1,2,3,4,5}
set2 = {2,4,6,8,10}
print(set1 - set2)  # differce

set1 = {1,2,3,4,5}
set2 = {2,4,6,8,10}
print(set1^set2) # symmetric difference

list = {1,2,1,2,3,4,4,5,5,6,6,7,7,8,8,9}
uniqueset = set(list)
print(uniqueset)

list1 = {1,2,2,3,3,4,5}
list2 = {6,6,7,66,55,10}
mergeresult = set(list1) | set(list2)
print(mergeresult)