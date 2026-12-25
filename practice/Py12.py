import bisect
mylist=[10,20,30,40,50, 60,70]
print ("the list in sorted order is")
print (mylist)
ITEM=int (input ("enter new element to be inserted:"))
#index=bisect.bisect (mylist, ITEM)
index=bisect.insort (mylist, ITEM)
print (ITEM, "inserted at index", index)
print ("new list")
print (mylist)
