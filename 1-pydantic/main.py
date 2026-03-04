from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# modèle de base avec différentes contraintes
class User(BaseModel):
    id: int
    name: str = Field(min_length=3, max_length=50)
    email: EmailStr
    age: Optional[int] = Field(default=None, gt=0)

# valid data example
data_correct = {
    "id": 1,
    "name": "Mahmoud",
    "email": "MAhmoud@email.com",
    "age": 22
}

user = User(**data_correct)
print("Utilisateur valide :", user)
print("Dictionnaire exporté :", user.model_dump())

# invalid data to demonstrate validation error
try:
    bad = User(id="not-an-int", name="A", email="not-an-email")
except Exception as e:
    print("Erreur de validation (comme prévu) :", e)

# nested model example
class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class Person(BaseModel):
    name: str
    address: Address

nested = Person(name="Alice", address={"street": "123 Rue", "city": "Paris", "zip_code": "75000"})
print("Modèle imbriqué :", nested)
