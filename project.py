def symmetric_difference(set1, set2):
   
    result = set1 ^ set2
    return result


def symmetric_difference_manual(set1, set2):
   
    union = set1 | set2
    intersection = set1 & set2
    result = union - intersection
    return result


set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("Set A:", set_a)
print("Set B:", set_b)
print()

result1 = symmetric_difference(set_a, set_b)
print("Symmetric Difference (^ operator)  :", result1)

print()
print("Elements only in A:", set_a - set_b)
print("Elements only in B:", set_b - set_a)