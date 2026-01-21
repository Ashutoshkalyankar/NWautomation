x = ["apple","mango","orange","watermelon"]
y = ["mango","orange"]
z = ["orange"]

timepass1 = []
timepass = list(map(lambda data : data in x,y))
print(timepass)