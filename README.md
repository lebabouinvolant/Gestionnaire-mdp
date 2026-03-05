# Gestionnaire de mots de passe

Application Python pour stocker et gérer localement des mots de passe chiffrés. Interface graphique avec CustomTkinter.

## Fonctionnalités principales

- Chiffrement AES-256 (CBC) des identifiants et mots de passe
- Mot de passe maître (hashé SHA-256)
- Ajout, suppression, recherche et affichage des mots de passe
- Générateur de mots de passe aléatoires
- Copie rapide dans le presse-papier
- Déconnexion automatique après 5 minutes d'inactivité

## Installation

Prérequis : Python 3.7+

Installer les dépendances :

```bash
pip install customtkinter pyperclip pycryptodome
```

Lancer l'application :

```bash
python "mdp gestionnaire.py"
```

## Utilisation

1. Créez ou ouvrez une base de données (.mdp)
2. Définissez un mot de passe maître (à conserver, non récupérable)
3. Ajoutez, recherchez, copiez ou supprimez vos identifiants

## Sécurité et limites

- Toutes les données sont chiffrées localement
- Le mot de passe maître n'est pas récupérable
- Le fichier .mdp doit être sauvegardé manuellement
- ATTENTION A NE PAS UTILISER EN PRODUCTION, CE PROGRAMME UTILISE PICKLES, CE QUI N'EST PAS SAFE

## Structure du projet

```
Gestionnaire mdp/
├── mdp gestionnaire.py
├── ma base de données.mdp
└── README.md
```

## Licence

Projet sous licence MIT.
