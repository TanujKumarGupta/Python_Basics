def sq(n):
    #cant print
    '''this is doc string which can be printed only in first line of f'''
    '''will it'''
    print(n**2)
sq(25)
print(sq.__doc__)

s={2,4,6,2,4}
print(s)

emp=set() #if you do emp={} this is empty dict
for val in s:
    print(val)

'''
s1.union(s2) to make new and s1.update(s2) to add in s1
intersection() and intersection_update()
symmetric_difference() and symmetric_difference_update() aub-anb
diiference and update
isdisjoint(),issuperset(),issubset()
add() to add one element
remove()/discard() remove throws error
what=pop() removes random element
del to delete and clear to remove all elements
if "ele" in s:

'''