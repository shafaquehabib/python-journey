# print text on the screen
print("hello, world")

# ask the user for their name and store it in the variable name
name = input("What's your name? ")

# print two things separated by a space (two arguments)
print("hello,", name)

# named parameter: end="" stops print from starting a new line
print("hello, ", end="")
print(name)

# sep= changes what goes between the arguments
print("hello", name, sep=", ")

# escape a quote inside a string using a backslash
print("He said \"hello\"")

# f-string: puts the variable directly inside the text
print(f"hello, {name}")

# strip() removes extra spaces from both ends
name = name.strip()

# title() capitalizes the first letter of each word
name = name.title()

# strip and title chained together in one line
name = input("What's your full name? ").strip().title()

# split() breaks the text into a first and last name at the space
first, last = name.split(" ")

# print a greeting with only the first name
print(f"hello, {first}")
