# opening the file to read
f = open ("d:\\aa.txt", "r")
List = f.readlines ()
print (List)
f.close ()

# opening the new file to write
newf = open ("d:\\aa.txt", "w")
for line in List:
    if 'a' or 'A' in line:
       continue
    newf.write (line)
newf. close ()
