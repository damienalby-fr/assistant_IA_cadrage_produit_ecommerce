# Assistant de cadrage produit e-commerce B2B

Petit prototype qui transforme une demande métier en première proposition de user story, de critères d’acceptation, de questions ouvertes, de dépendances et de tâches à examiner.

## Pourquoi ce projet

Depuis une vingtaine d’années, j’évolue dans le digital et l’e-commerce, d’abord en agence puis chez l’annonceur. Mon parcours associe une expérience opérationnelle du commerce en ligne et le pilotage de projets. J’ai occupé des fonctions de chef de projet, de RSI, de responsable et de directeur e-commerce dans des structures variées, du retail aux services, en B2B comme en B2C.

Mon expérience couvre un large périmètre : acquisition, référencement naturel et payant (SEO/SEA), fidélisation, marketing automation, CRM et animation commerciale.

J’ai piloté plusieurs refontes de sites e-commerce, contribué à la mise en place d’un ERP et travaillé sur des configurateurs. J’ai également utilisé différents CMS, notamment PrestaShop, Magento, WooCommerce et Shopify. Chez Rapid Flyer, j’ai exercé pendant plusieurs années comme Product Owner et Product Manager en environnement Agile, notamment sur des projets de refonte de sites et de configurateurs.

Ce prototype illustre ma façon de relier un besoin métier à un cadrage produit exploitable par une équipe, en utilisant l’IA comme aide à la réflexion et en gardant une validation humaine des propositions.


## Fonctionnement

1. L’utilisateur décrit une demande e-commerce B2B.
2. L’application envoie le brief au modèle via l’API OpenAI Responses.
3. Le modèle propose une reformulation, une user story, des critères d’acceptation au format Given / When / Then, des questions, des risques et une première découpe en tâches.
4. L’utilisateur relit la proposition et peut la télécharger en Markdown.

L’application demande au modèle de ne pas inventer les informations absentes et de faire ressortir les questions à clarifier. Cette consigne réduit les risques d’ambiguïté, mais ne garantit pas l’exactitude : une personne doit vérifier le résultat.

## Démarrage local

Prérequis : Python 3.10 ou plus récent et une clé API OpenAI. L’accès à l’API est distinct d’un abonnement ChatGPT.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Ouvrir .env et remplacer le texte d’exemple par la clé API, sans guillemets
streamlit run app.py
```

Sous Windows PowerShell, active l’environnement avec `.venv\Scripts\Activate.ps1`, puis suis les mêmes étapes pour créer le fichier `.env`.


## Exemple de brief

> Sur notre site B2B, un acheteur doit pouvoir demander un devis pour plusieurs références du catalogue. Le commercial doit retrouver la demande dans son espace de suivi. Les règles de prix et le délai de réponse restent à préciser.

## Limites

- Prototype de démonstration, sans connexion à un site e-commerce, un ERP, un PIM ou un backlog.
- Aucun jeu de données client n’est utilisé.
- Les critères et tâches générés sont des propositions, pas des exigences validées.
- Le prototype n’a pas été évalué sur un jeu de briefs représentatif ; il ne permet donc pas de revendiquer un niveau de performance.


## Usage de l’IA dans la réalisation

Ce prototype a été conçu et développé avec l’aide de Codex, un assistant IA, pour cadrer le cas d’usage et produire une première version du code et de la documentation. Avant de présenter le projet comme finalisé, je dois exécuter l’application, vérifier le parcours de bout en bout, corriger les problèmes éventuels et être en mesure d’expliquer les choix réalisés.

## Pistes d’évolution

- Ajouter une grille de relecture permettant au Product Manager de valider ou modifier chaque critère.
- Comparer les propositions générées à une grille de qualité définie par l’équipe.
- Ajouter un export structuré pour préparer une création de ticket, sans l’envoyer automatiquement.
