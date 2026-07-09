#list can have negative indexing
marks=[1,"hgsu"]
if 7 in marks:
    print("yes")

#using {} will make set not list
newmarks=[1,2,3,4,5,6]
print(newmarks)
print(newmarks[1:5:2])

lst=[i*i for i in range(5) if i%2==0]
print(lst)


'''list.append() to add in last
list.sort() works for list of string using alphabetic also list.sort(reverse=True) to reverse
l.index(x) returns the index of x in l
l.count()
l.reverse()
l.insert(index,what to)
to add one list inother l1.extend(l2) this will add l2 in l1
'''
l=[1,2,3]
m=l # ref of l not copy to make copy do m=l.copy()
m[0]=0
print(l)