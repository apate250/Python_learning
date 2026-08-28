import json
from pprint import pprint #used for print function, like specifying the width
# json files work on a key<-> value pair
# arrays in json are same as list in python
with open('My_learning/my_first_json.json','r') as file:
    catalog = json.load(file)

pprint(catalog["products"], width=40)
print(catalog["products"][0]["name"]) #syntax is name_json[header][first element][key_name]


#use for loop to display is_male from a json file

for value in catalog["products"]:
    print(value["is_male"])
