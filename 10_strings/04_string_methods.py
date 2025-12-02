s="hello world" #Strings are immutable

# s[0]="R" #  we cannot do this

# a=len(s)
# print(a)
# print(s.upper())
# print(s.lower())
# print(s.capitalize()) # first character will be capitalized

# z=" hello world "
# print(z.strip())
# print(z.lstrip())
# print(z.rstrip())

# text="Python is fun"
# print(text.find("is"))
# print(text.replace("fun","awesome"))


# text="Apples,Bananas,Pineapples"
# print(text.split(","))
# print(",".join(['Apples', 'Bananas', 'Pineapples']))


text="Python123"
print(text.isalpha())
print(text.isdigit())
print(text.isalnum())
print(text.isspace())