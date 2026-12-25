f=open("d:\\detail.txt", "r")
while str:
    c=f.read ()
print (c)
v=0
cons=0
low=0
upp=0
for ch in c:
    if(ch.islower ()):
       low=low+1
    elif(ch.isupper () ) :
         upp+=1
    ch=ch. lower ()
    if(ch in['a','e','i','o','u']):
       v+=1
    elif(ch in ['b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p',
                'g', 'r', 's', 't', 'v', 'w', 'x', 'y', 'z' , ] ) :

         cons+=1
f.close ()
print ("vowels are:", v)
print ("consonants are:", cons)
print ("lower case are:", low)
print ("uppercase are: ", upp)
