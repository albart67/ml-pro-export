<div align="center">
    <img src="https://github.com/user-attachments/assets/4f74dcb8-b636-48c9-b1fd-8dcd3b8c84fb" alt="Logo" height="120" width="210">
</div>

<h1 align="center">Formation Docker</h1>

Ce cours est divisé en plusieurs petits projets pratiques pour vous aider à apprendre Docker de manière progressive et efficace. Chaque projet se concentre sur un aspect spécifique de Docker, vous permettant ainsi de maîtriser les concepts clés étape par étape.

### Projet 1 - Introduction à Docker

Ici, on va commencer avec un projet minimal pour découvrir le Dockerfile et les commandes de base. Puis on ajoutera Python avec `uv` et on parlera un tout petit peu d'optimisation.

### Projet 2 - Volumes et ports

On va parler des volumes et ports, et pour ça on va créer une application de "Casier" avec Streamlit, qui va simplement permettre de stocker des fichiers dans un dossier partagé entre le conteneur et la machine hôte (qu'on appellera aussi "bind mount").

### Projet 3 - Transition vers Docker Compose

Ici, on va faire une transition vers Docker Compose, en migrant notre application de casier vers Docker Compose.

### Projet 4 - Application web complète

On va créer une application web complète avec un frontend Streamlit, un backend FastAPI et une base de données PostgreSQL, en utilisant Docker Compose pour orchestrer les différents services (on parlera d'architecture microservices). On verra aussi quelques points sur la sécurité et la fiabilité des applications conteneurisées.

### Projet 5 - Application de Machine Learning

Pour finir, on va créer une application de machine learning complète en poussant les notions plus loin, avec un modèle de machine learning servi via FastAPI, un frontend Streamlit pour l'interface utilisateur. On utilisera Docker Compose pour orchestrer le tout, et on abordera des sujets avancés comme le multi-stage build, le hot reload et les devcontainers pour le développement, et comment garder son environnement Docker propre et optimisé.