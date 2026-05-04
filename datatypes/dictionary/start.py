# Dictionary
# this is a built in data structure used to store data in key :value air. Each key value pair in a dictionary is separated bya collon, whereas each key is separated by a comma . Values in a dictionary can be of any datatype and can be duplicated but keys ant be reapeted and must be immutable.
# Characteristics
# 1.Contains Key-Value pairs- each enrty consists of a unique key and an associated value e.g
# Mutible values can be changed after creaton
# Unique and immutable keys - keys must be of an immutable type(like strings, numbers or tupleand connot be duplicated.Values can be of any datatype and can repeat/duplicate)
# Keys are case sensitive name will be intreperated diffrently from name

empty={}
print(empty)

my_dict={"brand":"Toyota","model":"camry","year":2020}
print(my_dict)

bigger={
    "name":"Alice",
    "age":30,
    "city":"New York",
    "hobbies":["reading","travelling","cooking"],
    "education":{
        "degree":"Batchelor's",
        "major":"Computer Science",
        "university":"XYZ University"
    }
}
print(bigger)
print(bigger["city"])
print(bigger['education']['degree'])
print(bigger["education"]["university"])
print(bigger['hobbies'][1])

sample_data={
    "name":"Alice",
    "age":30,
    "location":{
        "country":"Wonderland",
        "city":"Heart City",
        "coordinates":{
            "latitude":52.5163,
            "longitude":13.3777

        }
    },
    "skills":[
        {"name":"Python","level":"advanced"},
        {"name":"Matchine learning","level":"intermediate"},
        {"name":"data Analysis","level":"advanced"}
    ],
"experience":[
    {"company":"Techcorp","role":"Data scientist","years":3},
    {"company":"Dta Analysis","level":"advanced"}
     
]
}
print(sample_data)
print(sample_data["experience"][0]["company"])
print(sample_data["experience"][1]["company"])

print(sample_data["skills"][1]["name"])

def get_experience(dict):
    name= dict["name"]
    first_company=dict["experience"][0]["company"]
    years=dict["experience"][0]["years"]
    print(f"{name} worked with {first_company} for {years} years")
get_experience(sample_data)

def get_skills(dict):
    name= dict["name"]
    first_name=dict["skills"][0]["name"]
    level=dict["skills"][1]["name"]
    level2=dict["skills"][2]["name"]
    print(f"{name} is skilled in {first_name}, {level} and {level2}")
get_skills(sample_data)
