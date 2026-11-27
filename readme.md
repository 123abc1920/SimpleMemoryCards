# Simple Memory Cards

Simple app for flipping cards and memorizing words. App contains main screen with one card:

![Main screen]()

and the second screen with dictionary:

![Dictionary screen]()

## Installation

1. Clone git repository:

```
git clone
```
2. Create an .env file next to the .env.example:

```
APP_NAME=Simple Memory Cards
SECRET_KEY=CHANGE-ME
APP_HOST=127.0.0.1
APP_PORT=8000

DB_NAME=./data/cards.db

DB_URL_PREFIX=sqlite+aiosqlite

CLIENT=dist
```

__Fill in the SECKRET_KEY field of your choice.__

2. Run docker-compose.yml:

```
docker compose up -d
```

## Special features

- At your ```localhost:APP_PORT/docs``` you can interact directly with the database using Swagger API.

- You database are in the docker volume cards_data.

- To delete docker container use:
```
docker compose down
```
This command saves your database with your dictionary in the docker volume.

---
---

### __WARNING!!!__ the next command deletes __ALL__ of your data permanently:

- To delete docker container and all app data (your dictionary) use:
```
docker compose down -v
```