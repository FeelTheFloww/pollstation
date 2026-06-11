# PollStation

[English](README.md) | **Français**

## Lancer le projet

Installer les dépendances :

```bash
pip install -r requirements.txt
```

Démarrer l'API :

```bash
uvicorn main:app
```

Si la commande uvicorn n'est pas reconnue :

```bash
python -m uvicorn main:app
```

L'API tourne sur http://localhost:8000. La documentation interactive (Swagger) est dispo sur http://localhost:8000/docs

---

## Organisation du code

Le projet est séparé en quatre dossiers avec chacun leur rôle :

- `models/` contient les classes SQLAlchemy qui décrivent les tables de la base (Poll, Option, Vote).
- `schemas/` contient les modèles Pydantic.
- `dao/` contient les fonctions qui parlent directement à la base de données : créer, lire, modifier, supprimer.
- `services/` contient la logique métier 
- `controllers/` contient les routes FastAPI.

---

## Routes

### `POST /polls` — Créer un sondage

**Body :**
```json
{
  "question": "Pour Ou Contre ?",
  "options": ["Pour", "Contre"],
  "closes_at": "2027-01-01T00:00:00"
}
```

`closes_at` est optionnel. Si renseigné, la date doit être dans le futur.
`options` doit contenir au minimum 2 éléments.

**Réponse `201` :**
```json
{
  "id": 1,
  "question": "Pour Ou Contre ?",
  "status": "open",
  "closes_at": "2027-01-01T00:00:00"
}
```

**Erreurs :**
- `400` — règle métier non respectée (moins de 2 options, date passée, option vide)
- `422` — corps de requête invalide (champ manquant ou mauvais type)

---

### `GET /polls` — Lister les sondages

**Query param optionnel :** `?status=open` ou `?status=closed`

**Réponse `200` :**
```json
[
  { "id": 1, "question": "Pour Ou Contre ?", "status": "open", "closes_at": null },
  { "id": 2, "question": "Oui ou Non ?", "status": "closed", "closes_at": "2027-04-01T00:00:00" }
]
```

---

### `GET /polls/{poll_id}` — Détail d'un sondage

Retourne le sondage avec la liste de ses options (et leur `id`). C'est cette route qu'il faut appeler avant de voter pour connaître les `option_id` disponibles.

**Réponse `200` :**
```json
{
  "id": 1,
  "question": "Pour Ou Contre ??",
  "status": "open",
  "closes_at": null,
  "options": [
    { "id": 1, "text": "Pour" },
    { "id": 2, "text": "Contre" }
  ]
}
```

**Erreurs :**
- `404` — sondage introuvable

---

### `POST /polls/{poll_id}/vote` — Voter

Pour voter, il faut d'abord appeler `GET /polls/{poll_id}` pour récupérer les `id` des options disponibles.

**Body :**
```json
{
  "option_id": 1,
  "voter_token": "flo-1"
}
```

- `option_id` : l'identifiant de l'option choisie (visible dans `GET /polls/{id}`)
- `voter_token` : une chaîne libre choisie par le client (ex. un UUID). Ce token permet d'identifier le votant de façon anonyme, de manière unique par sondage.

**Réponse `201` :**
```json
{
  "id": 1,
  "poll_id": 1,
  "option_id": 2
}
```

**Erreurs :**
- `404` — sondage ou option introuvable
- `409` — sondage fermé, ou ce token a déjà voté sur ce sondage
- `400` — l'option n'appartient pas au sondage

---

### `GET /polls/{poll_id}/results` — Résultats d'un sondage

**Réponse `200` :**
```json
{
  "poll_id": 1,
  "total": 2,
  "options": [
    { "id": 1, "text": "Pour", "votes": 1, "percent": 68.0 },
    { "id": 2, "text": "Contre",     "votes": 1, "percent": 32.0 },
  ]
}
```

**Erreurs :**
- `404` — sondage introuvable

---

### `DELETE /polls/{poll_id}` — Supprimer un sondage

Supprime le sondage et ses options. Impossible si le sondage a déjà reçu des votes.

**Réponse `204` :** corps vide

**Erreurs :**
- `404` — sondage introuvable
- `409` — le sondage a des votes, suppression refusée

---

### `GET /stats` — Statistiques globales

**Réponse `200` :**
```json
{
  "polls": 3,
  "votes": 7,
  "top_poll": { "id": 1, "question": "Quel est le meilleur langage ?" }
}
```

`top_poll` vaut `null` s'il n'y a aucun vote.

---
