#Questions:
#1, Print hello name
first_name= input("enter your first name :  ")
second_name= input("enter the second name:  ")

#2,concact the first and second name
join=(first_name+" "+second_name)
print(f"Hello {join}, hope you are doing well")

#3,Length of the character
result=(len(join))
print(f"the total length of the name is {result}")

# 4,Upper case of the word
upper=(join.upper())
print(f"The upper case for the {join} is {upper}")

#5,read the first ccharacter of the word and print it
read=(join [0])
print(f"{read}")
