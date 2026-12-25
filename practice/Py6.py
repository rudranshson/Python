myfile=open ("D:\sample.txt" ,"r")
a=myfile.readlines ()
myfile.seek (0)
for i in range (len(a) ):
    al=myfile.readline ()
    b=al.split ()
    print ("#".join (b))
    myfile.close ()
