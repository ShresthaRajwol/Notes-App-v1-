import json
notes = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "content": "Understand API development"
    },
    {
        "id": 2,
        "title": "Learn JSON",
        "content": "Understand file storage"
    }
]


with open("json_file1.json","w") as file:
    json.dump(notes,file,indent=4)

print("notes saved successfully!")


with open("json_file1.json","r") as file:
    saved_notes=json.load(file)

print(saved_notes)