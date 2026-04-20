# Doc to PDF Converter (WSL)

Ce projet est un script Python simple et efficace pour convertir massivement des fichiers Microsoft Word (`.doc`) en format PDF en utilisant LibreOffice au sein d'un environnement WSL (Windows Subsystem for Linux).

## 🚀 Fonctionnalités

- **Conversion en masse** : Convertit automatiquement tous les fichiers `.doc` du dossier `docs/`.
- **Headless Mode** : Utilise LibreOffice en arrière-plan sans interface graphique.
- **Gestion WSL** : Optimisé pour fonctionner sur les fichiers montés de Windows (`/mnt/c/`).

## 📋 Prérequis

Pour que le script fonctionne, vous devez avoir installé LibreOffice et son module Writer dans votre distribution Linux (WSL).

### Installation des dépendances

Exécutez les commandes suivantes dans votre terminal WSL :

```bash
sudo apt-get update
sudo apt-get install -y libreoffice-writer python3
```

## 🛠️ Structure du Projet

```text
.
├── docs/       # Placez vos fichiers .doc ici
├── pdfs/       # Les fichiers convertis apparaîtront ici
├── convert.py  # Le script de conversion
└── README.md   # Documentation
```

## 💻 Utilisation

1.  Placez vos fichiers `.doc` dans le dossier `docs/`.
2.  Lancez le script de conversion :
    ```bash
    python3 convert.py
    ```
3.  Récupérez vos fichiers PDF dans le dossier `pdfs/`.

## ⚙️ Comment ça marche ?

Le script utilise la commande `soffice` (LibreOffice) avec les paramètres suivants :
- `--headless` : Ne lance pas l'interface graphique.
- `--convert-to pdf` : Spécifie le format de sortie.
- `-env:UserInstallation` : Utilise un profil temporaire pour éviter les conflits d'accès concurrents.

---
*Créé avec ❤️ pour automatiser vos conversions.*
