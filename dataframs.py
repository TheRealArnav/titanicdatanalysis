import numpy as np

import pandas as p



dictionary = {"Tom":[4,34,2], "Bill":[12,55,6]}
dictionary2 = {"Name":["Tom ","Bill"], "Work Experience":[4,12], "Age":[34,55], "Years working at same company": [2,6]}

frame = p.DataFrame(dictionary2)
print(frame)
print(type(frame))

file = p.read_csv(r"C:\DataScience\titanic.csv")
print(file)
print(file.head(10))
print(file.tail(10))
file.info()
print(file.describe())

print(file.shape)

print(file["Age"])
print(file["Age"].mean())

print(file["Fare"].max())

print(file["Pclass"].median())

print(file[["Name","Pclass"]].head(5))

print(file[file["Age"]>18])

print(file[(file["Age"]>18) & (file["Pclass"]==1)])

print(file[(file["Age"]>30)|(file["Pclass"] == 2) ])

print(file.iloc[200:250,1:6])

print(file.loc[file["Age"]<18,["Name","Pclass","Age"]])

print(file.iloc[0:3,2:3])
print(file.loc[0:3,["Age","Name"]])

file.loc[0:3,["Name"]] = ["Jon", "Adam", "Bob", "Nicholas"]

print(file.loc[0:3,["Name"]])


file["Discounted_Fare"] = file["Fare"]//2

file.info()

print(file.head(10))


file.rename(columns={"Pclass":"Class","Discounted_Fare":"D_fare"},inplace=True)
file.to_csv("Titanic2.csv")

file.info()

print(file["Age"].sort_values(ascending=False))

print(file.sort_values(by="Age",inplace = True,ascending=False))

print(file.head(5))


file["Sex"] = file["Sex"].replace({"male":"M","female":"F"})
print(file.head(5))


grouppclass = file.groupby(by = "Class")


print(grouppclass[["Age","Fare"]].mean())


groupgender = file.groupby(by = ["Class","Sex"])

print(groupgender[["Age","Fare"]].mean())

print(file.agg({"Age":["min","max","mean"],"Fare":["mean","sum"],"Name":"count"}))




