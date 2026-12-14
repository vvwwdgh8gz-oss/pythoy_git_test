lucy_numbers = [3, 5, 12, 23, 534, 24]
friends = ["David", "Kevin", "Terry"]
friends.extend(lucy_numbers)
print(friends)

friends.append("David")
print(friends)

friends2 = friends.copy()
print(friends2)

print(friends.count("David"))
print(friends.index("Kevin"))

friends.insert(2, "Jessica")
print(friends)

friends.remove("Terry")
print(friends)

friends.pop()
print(friends)

friends.clear()
print(friends)

lucy_numbers.reverse()
print(lucy_numbers)

coordinates = (4, 7)
print(coordinates)
print(type(coordinates))
print(coordinates[1])
#oordinates[1] = 9          # TypeError: 'tuple' object does not support item assignment
#print(coordinates)

