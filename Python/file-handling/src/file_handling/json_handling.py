import json

json_obj = {
  "name": "Trupti",
  "age": 21,
  "City": "Pune",
  "Skills": ["Java", "Python", "Javascript", "Typesript", "Node.js", "React.js"]
}

text = json.dumps(json_obj, indent=2)
obj = json.loads(text)

# json.dumps() Python object -> JSON string
# json.loads() JSON string -> Python object
# json.dump() Python object -> JSON file
# json.load() JSON file -> Python object

with open("src/files/d.json", "w", encoding="utf-8") as f:
    json.dump(obj, f, indent=2)
    
with open("src/files/d.json", encoding="utf-8") as f:
    obj = json.load(f)
    print(obj)