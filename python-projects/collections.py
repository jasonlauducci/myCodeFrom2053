a = [10,20,30,40,50]
a.append(50)
a.append(5)
a.append(6)
a.append(7)
print(a)

a.remove(50) #removes first occurrence of the value
print(a)
a.pop() #removes the last element
print(a) 
a.pop(2) #removes element at index 2
print(a)

a.sort() #sorts the list lmao
print(a)
a.reverse() #reverses the list
print(a)

slice1 = a[:5] #up to 5, not including
slice2 = a[5:] #includes 5
print(slice1)
print(slice2)

b = a
print (a,b)
b[0] = 99
print(b)

c = a.copy() #makes a copy
c = a[:] #also mkaes a copy
num50 = a.count(50) #prints how many instances of 50 there are

empty = []
for i in a:
    if i >=20 and i <= 50:
        empty.append(i) # append all values between 20 and 50 to empty, print list
print (a)
print(empty)

empty = [0]*5
squares = []
for i in range(10):
    squares.append(i*i)
print(squares)

squares = [val*val for val in range (10) if val %2 == 0] #one-line syntax
print(squares)

fav_foods = {'kathleen':'tacos', 'steve':'pizza','sabrina':'pasta',
             'patrick':'chicken','michelle':'pasta'} #dictionary with key:value
print(fav_foods)
food = fav_foods['kathleen']
print(food)
fav_foods.get('patrick')
fav_foods.get('dan', 'none') #returns default value of 'none' if dan is not in the dictionary

for key,value in fav_foods.items():
    print(key,value)

for key in fav_foods:
    print(key)

if 'dan' in fav_foods:
    print("Dan's favorite food is", fav_foods['dan'])
else:
    fav_foods['dan'] = 'cookies'
print(fav_foods)

aset = {}
aset = set()
aset.add(1)
aset.add(2)
aset.add(3)
aset.add(3)
print(aset) #sets don't allow duplicates

no_dups = set([1,1,1,1,2,2,2,2,3,3,3])
