import requests
from pydantic import BaseModel

# simple modèle pour valider une réponse JSON
class Todo(BaseModel):
    userId: int
    id: int
    title: str
    completed: bool

# GET example
url = "https://jsonplaceholder.typicode.com/todos/1"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("Données GET brutes:", data)
    todo = Todo(**data)
    print("Objet validé:", todo)
else:
    print("Erreur GET:", response.status_code)

# POST example
post_url = "https://jsonplaceholder.typicode.com/posts"
payload = {"title": "foo", "body": "bar", "userId": 1}
post_resp = requests.post(post_url, json=payload)
if post_resp.status_code == 201:
    result = post_resp.json()
    print("Réponse POST:", result)
else:
    print("Erreur POST:", post_resp.status_code)