def avgofn(*nums):
    print(type(nums))
    sum=0
    for i in nums:
        sum+=i
    print(sum/len(nums))

avgofn(4,5,6)

def name(**dixt):
    print(dixt["fname"],dixt["mname"])

name(fname="tanuj",mname="kumar")
# * is of tupple and ** is for dict
#we can add in list but not in tuple