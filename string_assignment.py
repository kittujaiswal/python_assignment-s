# #Q1. Write a program to check if the word ‘am’ is present within a given string, and if so, return the index of its first occurrence. 
# # Output: 15 
# string = "Hello World, I am Programmer"
# print(string.find("am"))
# # Q2. Write a python program which takes string as input and replace every occurrence of input string in the given the list to ‘hii’ and 
# # also print list which have length of all the strings inside that list. Sample Input: 
# # Input_string : ‘am’ 
# # List = [‘I’ , ‘am’ , ‘programmer’ , ‘and’ , ‘I’ , ‘am’ , ‘coder’] 
# # Output:  [‘I’ , ‘hii’ , ‘programmer’ , ‘and’ , ‘I’ , ‘hii’ , ‘coder’] 
# # [1, 3, 10, 3, 1, 3, 5]
# Input_string = input("Enter the string : ")
# List = ["I" , "am" , "programmer" , "and" , "I" ,"am" , "coder"]
# lst = [] 
# for i in List:
#     if i == Input_string:
#         lst.append("hii")
#     else:
#         lst.append(i)
# print(lst)
# #Q3 Write a program to take two strings and an integer. The program should slice the first string till the given integer and concatenate the 
# # resulting substrings with the second string. 
# ip1 = input("Enter a string : ")
# ip2 = input("Enter a string : ")
# ip3 = eval(input("Enter a integer : "))
# ip1 = ip1[(ip3+1):]
# op = ip1+ip2
# print(op)
# # Q4. Write a python program which convert all occurrences of first character and last character of given string into ‘$’. 
# # Sample Input: ‘concatenation’ Output: $o$$ate$atio$
# inp = "concatination"
# chr1 , chr2 = inp[0] , inp[len(inp)-1]
# for i in inp:
#     if i == chr1 or i == chr2 :
#      inp = inp.replace(i,'$')
# print(inp)
# # Q5. Write a program to remove all vowels from a given string. 
# # Sample Input: ” concatenate” Output: cnctnt
# inp = "concatenate"
# inp1 = ""
# for i in inp:
#     if i not in "aeiouAEIOU":
#         inp1 += i
#     else:
#         continue
# print(inp1)
# # Q6. Write a python program which takes character as a input and count the occurrences of that character into the given string and convert all 
# # them into ‘#’. String = ‘programming’ Sample Input: g Output: 2 ‘pro#rammin#’
# string = "programming"
# str1 = ""
# chr = input("enter a character : ")
# for i in string:
#     if chr in string:
#         str1 = string.replace(chr,"#")
# print(string.count(chr),repr(str1))
# # Write a python program which takes string as an input and removes the character at even indices.Sample Input: ‘python’ Output: pto
# string = input("Enter a string : ")
# string1 = string[::2]
# print(string1)
# # Write a program that splits a given string into words, sorts the words in alphabetical order, and joins them back into a single string. 
# # String = ‘hello, i am a machine learning engineer’ ,Output = a am engineer hello, i learning machine
# string = 'hello, i am a machine learning engineer'
# string1 = string.split(" ")
# string1.sort()
# final = " ".join(string1)
# print(final)
# # Write a python program which takes string as input and swap first and last character of that string. Sample Input: ‘hello’ Output: ‘oellh’
# inp = 'hello'
# inp1 = list(inp)
# inp1[0],inp1[-1] = inp1[-1],inp1[0]
# final = "".join(inp1)
# print(final)
# # Q10. Write a program to check if a given string is a palindrome. Palindrome: The string is palindrome if the sequence of characters is in
# # same order from backward as well as forward reading. Example: wow, rotator, pop, noon.
# inp = input("Enter a string : ")
# rev = inp[::-1]
# if inp == rev:
#     print("string is palindrome")
# else:
#     print("string is not palindrome")
# # Q11. Write a python program which convert given list into a single string where each name is capitalized and separated by a semicolon. 
# lst1 = ['bhopal' , 'vidisha' , 'rewa' , 'bina']
# lst = []
# for i in lst1:
#    cap =  i.capitalize()
#    lst.append(cap)
# print(lst)
# # Write a Python program to check if a given string is a valid email address. Ex: example@domain.com Hint: Check ‘@’ comes earlier than ‘dot’
# inp = "example@domain.com"
# first_occ = inp.find("@")
# second_occ = inp.find(".")
# if first_occ < second_occ:
#     print("Email is Vaild")
# else:
#     print("Email is not Valid")
# # Write a Python program to reverse the order of words in a given string without reversing the individual words. 
# # Input: "Hello World from Python" Output: "Python from World Hello" 
# Inp = "Hello World from Python"
# lst = Inp.split(" ")
# print(repr(" ".join(lst[::-1])))
# # Write a Python program that takes a string and a character as input and returns a list of indices where the character occurs in the string. 
# # Input: "programming", 'm' Output: [6, 7]
# Input = "programming"
# chr = 'm'
# lst = []
# for i in range(0,len(Input)):
#     if Input[i] == chr:
#         lst.append(i)
# print(lst)
# # Write a Python program to remove all occurrences of a given substring from a string. Output: "This is a string for ing" 
# Inp = "This is a test string for testing" 
# word = "test"
# st = Inp.replace(word,"")
# print(repr(st))
# # Write a Python program to find all unique characters in a given string. Input: "programming" Output: ['p', 'o', 'r', 'g', 'a', 'm', 'i', 'n']
# inp = "programming"
# print(set(inp))
# # Write a Python program to count the number of words in a given string that start with a specific letter which was taken as a input. 
# # Input: "This is a test string for testing", 't' Output: 3
# Input = "This is a test string for testing"
# chr ='t'
# count = 0
# lst = (Input.lower()).split()
# for  i in lst:
#     if i.startswith(chr):
#         count+=1
# print(count)
# # Q7. Write a Python program to split a string into a list of words and then join them back into a single string with a hyphen - as a separator. 
# # Input: "Python is awesome" Output: "Python-is-awesome"
# Input = "Python is awesome"
# lst = Input.split()
# print("-".join(lst))
# Write a Python program to capitalize the first and last character of every word in a given string. Input: "hello world from python" 
# Output: "HellO WorlD FroM PythoN" 
# inp = "hello world from python"
# def capitalize_first_last(sentence):
#     return " ".join(
#         word[0].upper() + word[1:-1] + word[-1].upper() if len(word) > 1 else word.upper()
#         for word in sentence.split()
#     )
# output = capitalize_first_last(inp)
# print(output)
# Q9. Write a Python program to remove given special characters from a given string. Special characters include symbols like @, #, !. 
# Input: "Hello@World!123" Output: "HelloWorld123"
inp = "Hello@World!123"
inp1 = inp.replace("@","")
print(inp1.replace("!",""))