# Search Product Exa

Outil de recherche de produits sur le site **Exaprint** à partir des références de configuration produits de la boutique **Imprimerie Européenne**.

## Description
Cet outil a été créé pour le service PAO qui s'occupe des fichiers d'impression, afin de faciliter et d'automatiser la recherche de produits sur le site partenaire Exaprint. Il permet de convertir une référence interne (ING) ou une référence Exaprint (EXA) en un lien direct vers la page de configuration exacte du produit sur le site Exaprint.

## Fonctionnalités
- **Recherche par référence** : Supporte les références "EXA" et "ING".
- **Interface graphique (GUI)** : Développée avec `customtkinter` pour un aspect moderne et premium.
- **Support multi-produits** : Gère une large gamme de produits (Flyers, Cartes, Dépliants, Brochures, Affiches, Rollups, Enveloppes, Tampons, Calendriers, Panneaux, etc.).
- **Analyse de configuration** : Traduit les codes de configuration techniques en descriptions lisibles.
- **Ouverture directe** : Bouton permettant d'ouvrir le lien généré directement dans le navigateur par défaut.

## Installation

1. Assurez-vous d'avoir Python installé.
2. Installez les dépendances nécessaires :
   ```bash
   pip install -r requirements.txt
   ```

## Utilisation

Lancez le script principal :
```bash
python search-product-exa.py
```

1. Saisissez la référence du produit dans le champ dédié.
2. Indiquez la quantité (si nécessaire, notamment pour les panneaux).
3. Sélectionnez l'origine de la référence (Exaprint ou Ing).
4. Cliquez sur **Valider**.
5. Les détails du produit s'afficheront dans la zone de texte.
6. Cliquez sur **Afficher la page** pour ouvrir le configurateur Exaprint.

## Structure du Projet
- `search-product-exa.py` : Script principal gérant l'interface graphique.
- `search.py` : Logique de dispatching des types de produits.
- `product.py` : Classe de base `Product` et logique de mapping des URL.
- `*_obj.py` : Classes spécifiques pour chaque type de produit (ex: `fly_obj.py`, `card_obj.py`).
- `librairy/` : Dossier contenant les dictionnaires de données et de traduction pour Exaprint et ING.

---
*Développé pour faciliter le flux de travail du service PAO d'Imprimerie Européenne.*
