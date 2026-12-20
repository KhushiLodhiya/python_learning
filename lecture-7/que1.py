# File I/O
# create a new file "practice.txt" using python. Add the following data in it :
# Hi everyone
# We are learning file I/O
# using java
# i like programming in java

with open("practice.txt","w") as f :
    f.write("Hi everyone\n")
    f.write("We are learning file I/O\n")
    f.write("using java\n")
    f.write("i like programming in java\n")