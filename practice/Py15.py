with open ("d:\\wordfile.txt","r") as fh:
    contents=fh.read()
wordlist=contents.split ()
high=0
for w in wordlist:
   wcount=wordlist.count (w)
   if wcount>high:
     high=wcount
     word=w
print ("the word'"+word+"'occurs maximum number of times,",high,"times.")

