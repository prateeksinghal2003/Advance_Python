names =("Kiran","Saou","Raj","Kiran")
comps=("dell","apple","Meta","dell")

#to join two tuples use zip
zipped=list(zip(names,comps))
print(zipped)

#using sets
zipped_set=set(zip(names,comps))
print(zipped_set)

#using dictionary
zipped_dict=dict(zip(names,comps))
print(zipped_dict)

#using for loops
for (name,comp) in zipped:
    print(name,comp)