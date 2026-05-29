list = ["aws","azure","gcp"]

list.append("asha")

list.insert(2,"kumar")
print(list)
print(list[0])
print(len(list))
list.remove(list[1])
print(list)
for cloud in list:
    print(cloud+" is a cloud provider")
for i in range(0,10):
    print(i)

