"""
Study notes on reading, parsing, writing, and custom-encoding JSON data in Python.

Notas de estudo sobre leitura, análise, escrita e codificação personalizada de dados JSON em Python.
"""

import json
from datetime import datetime

'''
user_data = {
    'name': 'Geovanna',
    'age': 20,
    'skills': ['Cooking', 'Empathy'],
}

# Write to a file with formatting
with open('user.json', 'w', encoding='utf-8') as file:
    json.dump(user_data, file, indent=4)

# Load JSON data from a file
with open('user.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# Access the data
print(data['name'])
print(data['age'])
'''

"""
# JSON string from an API or variable
json_string = '''
{
    "name": "Geovanna",
    "age": 20,
    "skills": ["Cooking", "Empathy"]
}'''

data = json.loads(json_string)
print(data['skills'][0])  # 'Cooking'
"""

"""
data = {
    "users": [
        {"id": 1, "name": "Geovanna"},
        {"id": 2, "name": "Matheus"}
    ]
}

# Access nested data
for user in data['users']:
    print(user['name'])
"""

"""
user_data = json.loads('''
{
    "name": "Geovanna",
    "age": 20,
    "skills": ["Cooking", "Empathy"]
}''')

# Check if a key exists
if 'email' in user_data:
    print('Email found!')
else:
    print('Email not found!')

# Get a value with a default fallback
name = user_data.get('name', 'N/A')
print(name)
"""

'''
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

def person_encoder(obj):
    if isinstance(obj, Person):
        return {"name": obj.name, "age": obj.age}
    raise TypeError("Not serializable")

p = Person("John", 30)
json_data = json.dumps(p, default=person_encoder)
'''

'''
try:
    # Try to parse potentially invalid JSON
    data = json.loads(json_string)

    # Safe access with get()
    name = data.get('name', 'Unknown')

except json.JSONDecodeError as e:
    print(f'Invalid JSON: {e}')

except Exception as e:
    print(f'Error: {e}')
'''


# Custom JSON encoder for special types
class CustomEncoder(json.JSONEncoder):
    """
    Custom JSON encoder that serializes datetime objects as ISO 8601 strings.

    Codificador JSON personalizado que serializa objetos datetime como strings ISO 8601.
    """

    def default(self, obj):
        """
        Convert unsupported Python objects into JSON-serializable representations.

        Converte objetos Python não suportados em representações serializáveis em JSON.
        """
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)


# Use with safe file handling
with open('data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, cls=CustomEncoder)
