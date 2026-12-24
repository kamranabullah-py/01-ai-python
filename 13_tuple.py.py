# TUPLE:
# tuple is a built-in python data type used to store multiple values in a single variable
# In these element maintaintheir positions
# We can not dirctly change,add or remove its elements
# Repeated values are allowed
# It can store different data types.


passwords = (1321,4321,4214,1110)
print(passwords[0])
# passwords[0]=1234 # because it is immutable(not changeable)
print(passwords)

print(passwords[0:2])
print(passwords[0: :2])
print(passwords[ : :-1])

for i in passwords:
    print(i)

# Typecasting (change one datatype into other datatype):
std_name = ("Ali","Ertugual","Usman")
chg_list = list(std_name)
chg_list.append("Muhammad")
print(type(chg_list))
print(f"{chg_list}")

tup1 = (1,2,3)
tup2 = (4,5,6)
tup3 =tup1 +tup2
print(tup3)

print(tup3.count(4))
print(min(tup3))
print(max(tup3))
print(sum(tup3))
print(tup3.index(2))
print(sorted(tup3))

t=(77,33,[0,21])
t[2].append(2)
print(t)

l=[2,4,6,(1,3)]
# l[3].append(4)

a=(1,2)
b=(3,4)
print(a+b*2)