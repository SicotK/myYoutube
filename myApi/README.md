# TIC-API3
## Installation et lancement
Nous allons vous expliquer ici les commandes pour installer et lancer le projet dans les meilleures conditions.


## Commandes

- `virtualenv -p python3 .venv`
   - Cette commande va nous permettre de créer un environnement virtuel avec `virtualenv` pour python3 (`-p python3`)
   - le `.venv`est le répertoire où se situe l'environnement



*  `source .venv/bin/activate`
  - Ici nous avons la commande pour activer l'environnement

- `pip install -r requirements.txt`
  - Dans le fichier `requirements.txt`il y a plusieurs modules renseignés avec leurs versions, ces modules sont essentiels pour le projet, donc il va falloir les installer.
  - Comme ça on a juste a lancer la commande pour pouvoir installer tous les modules d'un coup 


### Lancer le projet
  - Pour lancer le projet il va falloir faire la commande ` flask run` étant donné que nous utilisons **Flask**.
  - Par contre il faut lancer là où il y a le fichier `app.py`, pour nous il se trouve dans le dossier app.


# Informations sur les routes
## Liste
- user creation
  - Avec une méthode **POST**, la route se finit par **/user**, on prend quatre paramètres : "*username*", "*pseudo*", "*email*", "*password*";
  - La réponse **JSON** doit renvoyer : 
  ```json
  {
    "message" : "Ok" , 
    "data" : User 
    }
  ```
  - Reponse HHTP **201**
* authentification
  - Avec une méthode **POST**, la route se finit par **/auth**, on prend deux paramètres : "*login*" "*password*";
  - La réponse **JSON** doit renvoyer : 
  ```json
  {
    "message" : "OK" , 
    "data" : Token 
    }
  ```
  - Reponse HHTP **201**
+ user deletion
  - Avec une méthode **DELETE**, la route se finit par **/user/:id**;
  - Code HHTP de **204** 
- user update
  - Avec une méthode **PUT**, la route se finit par **/user/:id**, on prend quatre paramètres : "*username*", "*pseudo*", "*email*", "*password*";
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	  "message": "Ok",
	  "data": User,
    }
  ```
  - Reponse HHTP **200**
* user list
  - Avec une méthode **PUT**, la route se finit par **/users*, on prend quatre paramètres : "*pseudo*", "*page*", "*perPage*";
  - La réponse **JSON** doit renvoyer : 
  ```json
  {
	"message": "OK",
	"data": [
		User,
		...
	],
	"pager": {
		"current": int,
		"total": int
	}
  }
- users by id
  - Avec une méthode **GET**, la route se finit par **/user/:id**;
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	  "message": "Ok",
	  "data": User,
    }
  ```
  - Reponse HHTP **200**
* video creation
  - Avec une méthode **POST**, la route se finit par **/user/:id/video** on prend les paramètres : "*name*", "*source*";
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	  "message": "Ok",
	  "data": Video,
    }
  ```
  - Reponse HHTP **201**
- video list
  - Avec une méthode **GET**, la route se finit par **/user/:id**, on prend les paramètres : "*name*","*user*","*duration*","*page*","*perPage*";
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	"message": "OK",
	"data": [
		Video,
		...
	],
	"pager": {
		"current": int,
		"total": int
	  }
  }
  ```
  - Reponse HHTP **200**
* video list by user
  - Avec une méthode **GET**, la route se finit par **/user/:id/videos** on prend les paramètres : "*page*", "*perPage*";
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	"message": "OK",
	"data": [
		Video,
		...
	],
	"pager": {
		"current": int,
		"total": int
	  }
  }
  ```
  - Reponse HHTP **200**
- encoding video by id
  - Avec une méthode **PATCH**, la route se finit par **/video/:id** on prend en paramètres : "*format*", "*file*";
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	"message": "OK",
	"data": Video
  } 
  ```
  - Reponse HHTP **200**
* video update
  - Avec une méthode **PUT**, la route se finit par **/video/:id**  on prend en paramètres : "*name*", "*user*";
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	"message": "OK",
	"data": Video
  }
  ```
  - Reponse HHTP **200**
- video deletion
  - Avec une méthode **DELETE**, la route se finit par **/video/:id**;
  - Reponse HHTP **204**
* comment creation
  - Avec une méthode **POST**, la route se finit par **/video/:id/comment** on prend en paramètres : "*body*";
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	"message": "OK",
	"data": Comment
  }
  ```
  - Reponse HHTP **201**
- comment list
  - Avec une méthode **GET**, la route se finit par **/video/:id/comments** on prend les paramètres : "*page*", "*perPage*";
  - La réponse **JSON** doit renvoyer :
  ```json
  {
	"message": "OK",
	"data": [
		Comment,
		...
	],
	"pager": {
		"current": int,
		"total": int
	  }
  }
  ```
  - Reponse HHTP **200**

  # Informations sur les endpoints
  Le sujet nous a mis à disposition des simplifications concernant les endpoints que nous avons utilisés
  ## Liste 
- Retour des endpoints User :
  ```json
  {
    "id": int,
    "username": string,
    "pseudo": string,
    "created_at": datetime,
    "email*": string
  }
   ```
- Retour des endpoints Video :
  ```json
  {
    "id": int,
    "source": string,
    "created_at": datetime,
    "views": int,
    "enabled": boolean,
    "user": user,
    "format": {
        "1080": string,
        "720": string,
        "480": string,
        "360": string,
        "240": string,
        "144": string
    }
  }
   ```
- Retour du endpoint Token :
  ```json
  {
    "token": string,
    "user": user
  }
   ```
- Retour des endpoints Comments :
  ```json
  {
    "id": int,
    "body": string,
    "user": user
  }
   ```
  

