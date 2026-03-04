# TP Advanced Python

Ce dépôt contient les quatre premiers TP du cours avancé Python :
Pydantic, Requests, FastAPI et Streamlit. Chaque TP est dans son propre
sous-dossier, ce qui facilite la soumission sur GitHub.

## Structure

```
TP_Advanced_Python/
│
├── TP1_Pydantic/
│   └── main.py
│
├── TP2_Requests/
│   └── main.py
│
├── TP3_FastAPI/
│   └── main.py
│
└── TP4_Streamlit/
    └── app.py
```

## Contenu des TP

### TP1 – Pydantic
- Définir des modèles avec `BaseModel`.
- Champs de types variés (`str`, `int`, `float`, `bool`, `Optional`).
- Validation automatique (exemples valides et erreurs).
- Exemple de modèle imbriqué.

### TP2 – Requests
- Utiliser `requests` pour effectuer des appels HTTP.
- GET sur une API publique et validation avec Pydantic.
- POST de données JSON et affichage du résultat.

### TP3 – FastAPI
- API REST minimale avec `FastAPI` et `uvicorn`.
- Routes `GET` et `POST`.
- Schémas de requête/réponse basés sur Pydantic.
- Lecture via Swagger sur `/docs`.

### TP4 – Streamlit
- Interface web simple avec `streamlit`.
- Champs de saisie, affichage conditionnel, entrée numérique.
- Peut être utilisé pour visualiser les résultats d'une API.


## Mise en route

1. Créez un environnement virtuel Python (`python -m venv .venv`).
2. Activez-le (`& .\.venv\Scripts\Activate.ps1`).
3. Installez `requests` (les autres paquets sont simulés par des stubs).  
4. Lancez chaque script indépendamment selon les instructions de chaque dossier.

> Note : Python 3.15 alpha ne dispose pas de roues pour pydantic/fastapi/streamlit,
> nous utilisons des "stubs" pour que les exemples s'exécutent dans ce TP.


## Déploiement sur GitHub

- Créez un dépôt `TP_Advanced_Python` sur GitHub.
- Poussez la structure de dossiers ci-dessus.
- Ajoutez un lien vers le dépôt dans la plateforme de rendu du devoir.

Bonne chance pour la remise ! 🎓