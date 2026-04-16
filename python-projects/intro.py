print("Hello World!")
# this is a comment
'''
multi line comment
second line
'''
x = 100 # no data type or semicolon necessary
y = 5.5
x = "hello" # you can change a variable's data type
print (x)

x = 100+1
x = 100/10 # naturally prints as a float
print (int(x))
x = 100//10 # floor division, chops off decimal point
y = 5 % 2
print (y)

min_val = min([1,2,3,4,5])
x = 2**4 # 2^4
x = pow(2,4) # same thing

if x > 10: # colon and indent are necessary
    x = 5
    y = 10

if x > 10 and y < 5:
    print ("x greater than 10")
    y = 10

if x > 10 or y == 10:
    print("10")

if x<0:
    x=0
elif x>10:
    x=0
else:
    x=100

for i in range(5): # 0 up to 5, prints 0 to 4. can also do range (1,5) etc
    print (i)

list = [1,2,3,4,5]

for i in range(1, len(list), 2): # increments by 2
    print (i,list[i])

for i in range(len(list)-1, -1, 2): # format: start, end, increment
    print (i,list[i])

for i, num in enumerate(list): # prints the index and list
    print (i,num)

for val in list: # prints list
    print (val)

num = 0
while num < 10:
    print (num)
    num += 1

for i in range(1, 21):
    if i % 3 == 0:
        print (i)



numbers = [5,8,2,15,10,3,7]
for val in numbers:
    if val > 5:
        print(val)
        
num = 0
x = 0
while x < 50:
    if x % 2 == 0:
        num += x
    x += 1
print (num)

numbers = [1,2,3,4,5]
running_sum = []
total  = 0
for val in numbers:
    total  += val
    running_sum.append(total)
print(running_sum)

def hello():
    print("Hello World!")

def greeting(name = "Alice"):
    print ("Hello", name)

greeting ("Bob")


test = [0,3,8,4,5]
test2 = [2,34,2,7,3,5,8]

def swap(list):
    tmp = list [0]
    list [0] = list[len(list)-1]
    list [len(list)-1] = tmp
    print (list)

swap(test)
swap(test2)

demo  = "Kathleen's email address is"
email = "kathleen@gmail.com"

for c in demo: # prints every character as its own line
    print (c)
last_char = email[-1] # last value cause negative counts from the end
print (last_char)

domain = email[9:]
username = email[:9]

string = 'abcdefgh'
lastfour = string[-4:]
print(lastfour,lastfour)

alist = [1,2,3,4,5,6,7,8,9]
min = 5
max = 9
removed = [x for x in alist if x > min and x < max]
print (removed)


