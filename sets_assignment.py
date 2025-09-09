# # Write a Python program to create two sets, A and B, and find the elements 
# # that are common to both sets.  
# A = {1, 2, 3, 4, 5}  
# B = {4, 5, 6, 7, 8}
# print(A&B)#& will print intersection or common of both
# # Write a Python program to create two sets, X and Y, and find the elements 
# # that are unique to each set (not present in both).  
# X = {10, 20, 30, 40}  
# Y = {30, 40, 50, 60}
# print(X^Y)#symmetric difference will print unique element
# # Write a Python program to check if all elements of one set are contained 
# # within another set.  
# S1 = {1, 2, 3}  
# S2 = {1, 2, 3, 4, 5}
# print(S1.issubset(S2))
# # Write a Python program which create a new set from given two sets have 
# # only that elements which are not common.  
# A = {2, 4, 6}  
# B = {1, 3, 5}
# Z = A^B
# print(Z)
# Write a Python program to combine all elements from three different sets into one.  
# Set1 = {1, 2}  
# Set2 = {2, 3}  
# Set3 = {3, 4}
# print(Set1|Set2|Set3)
# #  Write a Python program to find all elements that are in one set but not in another.  
# A = {10, 20, 30}  
# B = {20, 30, 40} 
# print(A-B,B-A)
# #  Write a Python program to remove a specific element(n) from a set, but only if it exists in the set.  
# S = {1, 2, 3, 4, 5}
# S.discard(7)
# print(S)
########assignment2
# # Write a program to multiply all the float element in the set. set should be 
# # taken as input such that a set should contain integer float and string element. 
# # Input:- Enter a set:-{5, 'abc', 7, 8.0, 'def', '10.0', 11, 12.0, '123', 14.0} 
# # Output:- 1344.0
# A = eval(input("Enter a set :"))
# product = 1
# for i in A:
#     if type(i) == float:
#         product *= i
#         total = product
#     else:
#         continue
# print(product)
# #  Write a program to add all the integer element in a set and set should be 
# # taken as input such that a set should contain integer float and string element. 
# # Input:- Enter a set:-{5, 'abc', 7, 8.0, 'def', '10.0', 11, 12.0, '123', 14.0} 
# # Output:- 23
# X = eval(input("Enter the set :"))
# sum = 0
# for i in X:
#     if type(i) == int:
#         sum += i
#     else:
#         continue
# print(sum)
# # Write a Python program to convert all the even number of a set into a string and set should be user defined. 
# # Input:- Enter a set:-{5, 6, 7, 8, 9, 10, 11, 12, 13, 14} 
# # Output:- {'10', 5, 7, 9, 11, 13, '14', '6', '8', '12'}
# X = eval(input("Enter the set :"))
# Y = set()
# for i in X:
#     if i%2 == 0:
#       Y.add(str(i))
#     else:
#         Y.add(i)
# print(Y)
# # Write a Python program to convert all the odd number of a set into a float and set should be user defined. 
# # Input:- Enter a set:-{5, 6, 7, 8, 9, 10, 11, 12, 13, 14} 
# # Output:-{5.0, 6, 7.0, 8, 9.0, 10, 11.0, 12, 13.0, 14}
# X = eval(input("Enter the set :"))
# Y = set()
# for i in X:
#     if i%2 != 0:
#       Y.add(float(i))
#     else:
#         Y.add(i)
# print(Y)
# #  Write a program to convert all the integer element of a set into float and 
# # the float element of a set into integer and set should be user defined 
# # Input:- {5.0, 6, 7.0, 8, 9.0, 10, 11.0, 12, 13.0, 14} 
# # Output:- {5, 6.0, 7, 8.0, 9, 10.0, 11, 12.0, 13, 14.0}
# P = {5.0, 6, 7.0, 8, 9.0, 10, 11.0, 12, 13.0, 14} 
# Q = set()
# for i in P:
#     if type(i) == float:
#         Q.add(int(i))
#     elif type(i) == int:
#         Q.add(float(i))
#     else:
#         continue
# print(Q)
#########assignment3
# # Given two sets, A and B. Write a python program which find all elements that are in either A or B, 
# # but not in both. Create a third set with these elements. 
# A = {1, 2, 3, 4}  
# B = {3, 4, 5, 6} 
# C = A^B
# print(C)
# # Given two sets, X and Y. Write a python program which check if all elements of X are present 
# # within Y. If present, then remove those elements from Y; otherwise, add the elements of X to Y. 
# # Test case 1: X = {2, 4} 
# # Y = {1, 2, 3, 4, 5} 
# # Test case 2: X = {6, 7} 
# # Y = {1, 2, 3, 4, 5}
# Y = {1, 2, 3, 4, 5} 
# X = {6,7} 
# if X.issubset(Y) == True:
#     for i in X:
#      Y.remove(i)
# else:
#     for i in X:
#      Y.add(i)
# print(Y)
# # You are given three lists, L1, L2, and L3.  
# # Write a python program which combine all unique elements from these 
# # lists into a set.  After that, remove any elements that appear in all three lists.Hint: Use the concept of ‘set’
# L1 = [1, 2, 3, 4]  
# L2 = [3, 4, 5, 6]  
# L3 = [1, 4, 6, 7] 
# set1,set2,set3 = set(L1),set(L2),set(L3)
# combined = set1|set2|set3
# combined_all = set1&set2&set3
# result = combined - combined_all
# print(result)
# # Write a python program if a set and list is given then, for each element     
# # in L, if it's not already in S, add it; otherwise, remove it from S and then print S.  
# S = {1, 2, 3}  
# L = [2, 3, 4, 5] 
# # Output: {1, 4, 5}
# L1 = set(L)|S
# print(L1)
# # Write a python program which combine three sets, A, B, and C. Then, if any 
# # number in the set is greater than 10, remove all such numbers. 
# A = {2, 3, 5}  
# B = {5, 7, 11}  
# C = {11, 13, 17}
# L = A|B|C
# L = {x for x in L if x <= 10}
# print(L)
# Given two sets, X and Y,  
# X = {10, 20, 30, 40}  
# Y = {30, 40, 50, 60} 
# # Write a python program which find the common elements and store them in a new set. 
# # Then, create another set with elements that are unique to either X or Y, but not both.
# X = {10, 20, 30, 40}  
# Y = {30, 40, 50, 60}
# Z = X&Y
# print("common elements :",Z)
# unique = X-Y
# print(unique,"in X")
# unique_ele = Y-X
# print(unique_ele,"in Y")