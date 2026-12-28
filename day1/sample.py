# # nikhil
# """"""

# """ jhiygojpjh """

# a = 10
# b = 22.3
# c = 43
# gender = 'male'
# is_Active = True
# name = "raja"
# complex = 5j
# arr = [33,44,55]
# num = (11,22,33)
# color = {"green","yellow"}

# employeeDetail = {
#     "name":"nikhil",
#     "address":"bhiwandi",
#     "age":20
# }

# print("type of a value is ",type(a))
# print(b)
# print(c)
# print(gender)
# print(is_Active)
# print(name)
# print(complex)
# print(type(arr))
# print(type(num))
# print(type(color))
# print(color)
# print(employeeDetail["address"],employeeDetail["name"])














# Operators collect from website
print("+++++++++++++Arrithmetic opearator+++++++++++++++++++")
#  + - * / %
a = 10
b = 10
print("addition :: ", a+b)
print("addition :: ", a-b)
print("addition :: ", a*b)
print("addition :: ", a/b)  # quotent
print("addition :: ", a%b) # reminder


print("+++++++++++++Assignement opearator+++++++++++++++++++")

my_no = 12
my_Result =+ my_no  # 12 + my
print(my_no)



value11 = 10
fin_result = 10+1
print(fin_result)  # 11

value11 += 1  # value11 + 1
print(value11)
# 10 + 1 => 11

# +=   -=  *=  /=  %=


c = 10
c = c+c # 10+5
print("intial c value :: ", c)
x = 11
x += x #11 + 11
print(x)

t = 2
t *= t
print(t)

print("++++++++++++comparision/Relational opearator+++++++++++++++++++")
# operator   
# operand
# >  >=  < <= == !=
a = 200
b = 100
print(a==b) #false
print(a>b)  #True
print(a<b) # false
print(a >= b) # True
print(a <= b)# false
print(a>200) #200>=200

print("++++++++++++Logical opearator+++++++++++++++++++")
# AND --marrige
#  true true => true
#  true false => false
#  false true  => false
#  false false => false

# OR
#  true true => true
#  true false => true
#  false true  => true
#  false false => false


# OR --marriage ->  kideny...
a = 10
b = 14
print(a < b or b > 15) 
print(a > b or b < 15)
print(not(a > b))
print(100==100 and b!=14)
print(100==100 and  b==14)


print("++++++++++++Identity opearator(is(Same object) and is not(diff obejct)+++++++++++++++++++")
a = [1,2]  # 1010
b = a   # 1010
c = [1,2]  #2020
print(a is b)  #true
print(a is not b) # false
print(a is c) #false
print(a is not c)

my_str = "Raja"
my_str2 = my_str
print(my_str is my_str2)


# case sensitive -> check the char belong to given string or not
print("++++++++++++Membership opearator(in(present) and not in(not present)+++++++++++++++++++")
name = "Python"
print("p" in name)  #false
print("a" in name)  #false
print("t" in name) #true

print("++++++++++++Bitwise opearator (it work on binary) 4321+++++++++++++++++++")
a = 5
b = 4
print( a & b)

# 4321 -> 1001
#       ->1000
#==============
#          1000  
# 1000  -> 4


# 54321 
# 10000

# 54321 
# 10010

# 10000
# 10010
#=======
# 10000
