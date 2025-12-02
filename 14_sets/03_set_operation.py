a={4,8,9,87,90}
b={8,4,9,56,21}

c=a.union(b)
print(c)

d=a.intersection(b)
print(d)

e=a.difference(b) # means a-(a intersection b )
print(e)