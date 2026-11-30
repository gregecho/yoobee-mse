name = "Greg"
height = 1.87543
s = "Name: {0}, height:{1:.2f}".format(name, height)
print(s)

squares = [0,1,4,9,16,25,36,49]
print(squares[2:4])
print(squares[:2])
print(squares[2:])

# Replace
my_list = [1,3,5,7,9,11]
print(my_list)
my_list[2:4] = [-3,-9,-11,-13]
print(my_list)

# Insertion
my_list = [1,3,5]
my_list[2:2] = [-3,-9]
print(my_list)

strings = ['Hello', 'world', 'Python']
print(' '.join(strings))
print(','.join(strings))
print('\n'.join(strings))
print('-'.join(strings))
print(''.join(strings))

L = [1,2,2,3]
L2 = [4,5]

L.append(4) # 1,2,2,3,4
print(L)
last_item = L.pop() # 1,2,2,3
print(last_item)
index = L.index(2) # 1
print(index)
count = L.count(2) # 2
print(count)
L.extend(L2) # 1,2,2,3,4,5
combined_list = L + L2 # 1,2,2,3,4,5,4,5
print(combined_list)
L.insert(1,2) #1,2,2,2,3,4,5
L.remove(2)#1,2,2,3,4,5
L.pop(2) #1,2,2,3,4,5

bird_counts = {'kea':42, 'weka': 14, 'kiwi':56}
print(bird_counts.get('kea'))

print(bird_counts.get('kereru', 99))
print(bird_counts.keys())
print(bird_counts.items())