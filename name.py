import sys
#check for error
# sys.exit is just print but it exit
if len(sys.argv) <2:
  sys.exit("too few arg")

#print name tags
for arg in sys.argv[1:]:
    print("hello my name is",arg)