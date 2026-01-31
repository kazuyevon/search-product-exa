import webbrowser
import tkinter as tk
import customtkinter as ctk
from tkinter.messagebox import showinfo
from search import StartSearchExa

"""
Ce script gère l'interface graphique (GUI) de l'outil de recherche de produits Exaprint.
Il permet de saisir des références, de calculer les configurations et d'ouvrir
directement les pages produit sur le site Exaprint.
"""

# Liste des catégories de produits affichées au démarrage dans la zone de texte
texte_demarrage = "Flyers et accroche-portes\nCartes de visite, postales, correspondance, etc.\nDepliants\nBrochures agrafées\nAffiches standard et grand format\nTete de lettre\nRollups\nEnveloppes\nTampons et accessoires\nCalendriers\nAmalgames\nChemise à rabats\nPanneau\nCatalogue dos collé\nBrochure à Spirale"
root = ctk.CTk()
root.title("Recherche Produit Exaprint"
root.maxsize(800, 600)
# Configurer les colonnes de la fenêtre principale pour qu'elles prennent tout l'espace disponible
for i in range(8):
    root.grid_columnconfigure(i, weight=1)  # S'assurer que chaque colonne prend de l'espace


# Callback pour les options du menu
def optionmenu_callback(choice):
    if choice == "Créer":
        alert()
    if choice == "Editer":
        alert()
    if choice == "Quitter":
        root.quit
    if choice == "Couper":
        alert()
    if choice == "Copier":
        alert()
    if choice == "Coller":
        alert()
    if choice == "Aide":
        alert()
    if choice == "propos":
        alert()


# Variable pour stocker le lien du produit
link_product = ""
# Fonction principale de validation de la recherche
def valider():
    if not ref_exa.get():
        showinfo("Erreur", "Le champ de référence ne peut pas être vide.")
        return
    global link_product
    qty = str(quantity.get())
    
    # Appel de la fonction de recherche dans search.py
    ref, link_product, result = StartSearchExa(ref_exa.get(), origin.get(), qty)
    affichage = "\n" + ref + "\n"
    affichage += "\n" + link_product + "\n"
    affichage += "\n" +"\n" + result
    texte_affiche.configure(state="normal")  # Assurez-vous que le texte est modifiable
    texte_affiche.delete("1.0", "end")  # Effacez le texte précédent
    # Configuration des balises pour les couleurs
    texte_affiche.tag_config("rouge", foreground="red")
    texte_affiche.tag_config("vert", foreground="green")
    texte_affiche.tag_config("bleu", foreground="blue")
    texte_affiche.tag_config("normal", foreground="black")
    # Fonction interne pour insérer du texte avec gestion des couleurs ANSI
    def inserer_texte(texte):
        # Dictionnaire pour mapper les codes couleurs ANSI (issus de la console) aux balises Tkinter
        couleur_map = {
            '0': "/normal",
            '9': "rouge",
            '10': "vert",
            '12': "bleu",
            '15': "blanc"
        }
        # Remplacement des séquences ANSI par des balises personnalisées
        for code, tag in couleur_map.items():
            texte = texte.replace(f"\x1b[38;5;{code}m", f"<{tag}>")
            
        # Découpage et insertion selon les balises détectées
        for part in texte.split("</normal>"):
            if "</normal>" in part:
                texte_affiche.insert(tk.END, part.replace("</normal>", "") + "\n", "normal")
            else:
                for code, tag in couleur_map.items():
                    if f"<{tag}>" in part:
                        texte_affiche.insert(tk.END, part.replace(f"<{tag}>", "") + "\n", tag)
                        break
                else:
                    texte_affiche.insert(tk.END, part + "\n")

    # Insertion de texte formaté
    for texte in affichage.split("\n"):
        inserer_texte(texte)
    
    texte_affiche.configure(state="disabled")  # Rendre le texte non modifiable

# Fonction pour ouvrir le lien dans le navigateur
def afficher(link):
    if link:  # Vérifiez si le lien n'est pas vide
        link_product = link
        webbrowser.open(link_product)  # Ouvre le lien dans le navigateur par défaut
    else:
        showinfo("Alerte", "Aucun lien à afficher.")  # Alerte si le lien est vide

# Fonction pour réinitialiser les champs et l'affichage
def supprimer():
    global link_product  # Déclarer link_product comme global
    ref_exa.delete(0, "end")  # Supprime le texte de l'entrée de référence
    link_product = ""
    texte_affiche.configure(state="normal")  # Rendre le texte modifiable pour l'effacement
    texte_affiche.delete("1.0", "end")  # Effacez le texte précédent
    texte_affiche.insert("1.0", texte_demarrage)
    texte_affiche.configure(state="disabled")  # Rendre le texte non modifiable (lecture seule)

def alert():
    showinfo("alerte", "Bravo!")

# Bouton pour valider
def on_enter(event):
    valider()
for i in range(8):
    root.grid_columnconfigure(i, weight=1)
for i in range(4):
    root.grid_rowconfigure(i, weight=1)

label_ref_exa = ctk.CTkLabel(root, text="Entrer la référence :", anchor="w")
label_ref_exa.grid(row=1, column=0, columnspan=8, padx=10, pady=5, sticky="ew")
for i in range(8):
    label_ref_exa.grid_columnconfigure(i, weight=1)

# Case d'entrée de texte
ref_exa = ctk.CTkEntry(root, justify="left")
ref_exa.insert(0, "AMALA4 - 9a-135 OFF RECY GRIS-QR-PLIAGE-PRED-COUPE POSE-OFF-J6")  # Ajouter un texte d'exemple
ref_exa.grid(row=2, column=0, columnspan=8, padx=10, pady=5, sticky="ew")

label_quantity = ctk.CTkLabel(root, text="Entrer la quantité pour panneau :", anchor="w")
label_quantity.grid(row=3, column=0, columnspan=8, padx=10, pady=5, sticky="ew")
quantity = ctk.CTkEntry(root, justify="left")
quantity.insert(0, "1")  # Ajouter un texte d'exemple
quantity.grid(row=4, column=0, columnspan=8, padx=10, pady=5, sticky="ew")

# Frame gauche pour les choix d'origine (boutons radio)
frame_left = ctk.CTkFrame(root, border_width=2)
frame_left.grid(row=5, column=0, columnspan=2, padx=10, pady=5, sticky="nsew")
# Configuration de la grille pour la frame gauche
for i in range(7):
    frame_left.grid_columnconfigure(i, weight=1)

# Sélection de l'origine de la référence (Exaprint ou Boutique ING)
origin = ctk.StringVar(value="exa")
radio1 = ctk.CTkRadioButton(frame_left, text="Ref Exaprint", variable=origin, value="exa")
radio2 = ctk.CTkRadioButton(frame_left, text="Ref Ing", variable=origin, value="ing")
radio1.grid(row=0, column=0, pady=5, sticky="NSEW")
radio2.grid(row=1, column=0, pady=5, sticky="NSEW")

# Frame droite pour l'affichage des résultats
frame_right = ctk.CTkFrame(root, border_width=2)
frame_right.grid(row=5, column=1, columnspan=7, padx=10, pady=5, sticky="nsew")
for i in range(7):
    frame_right.grid_columnconfigure(i, weight=1)


# Label pour afficher le texte avec une barre de défilement verticale height=10, width=40
texte_affiche = ctk.CTkTextbox(frame_right, bg_color="white", width=600)
texte_affiche.grid(row=0, column=0, columnspan=8, sticky="nsew")
for i in range(8):
    texte_affiche.grid_columnconfigure(i, weight=1)

# # Bouton pour valider le texte
bouton_valider = ctk.CTkButton(root, text="Valider", command=lambda: valider())
bouton_valider.grid(row=6, column=0, padx=10, pady=5, sticky="ew")
root.bind('<Return>', on_enter) #Greffer au bouton entrer
# Bouton pour afficher la page
bouton_affichage = ctk.CTkButton(root, text="Afficher la page", command=lambda: afficher(link_product))
bouton_affichage.grid(row=6, column=1, padx=10, pady=5, sticky="ew")
texte_affiche.configure(state="normal")  # Rendre le texte modifiable
texte_affiche.insert("1.0", texte_demarrage)
texte_affiche.configure(state="disabled")  # Rendre le texte modifiable
# Bouton pour supprimer le texte
bouton_supprimer = ctk.CTkButton(root, text="Recommencer", command=lambda: supprimer())
bouton_supprimer.grid(row=6, column=2, padx=10, pady=5, sticky="ew")


    # Construction de la barre de menus standard
def Menubar(root):
    menubar = tk.Menu(root)
    
    # Menu Fichier
    menu1 = tk.Menu(menubar, tearoff=0)
    menu1.add_command(label="Créer", command= lambda: alert(), state="normal")
    menu1.add_command(label="Editer", command= lambda: alert(), state="disabled")
    menu1.add_separator()
    menu1.add_command(label="Quitter", command= lambda: root.quit)
    menubar.add_cascade(label="Fichier", menu=menu1)

    # Menu Edition
    menu2 = tk.Menu(menubar, tearoff=0)
    menu2.add_command(label="Couper", command= lambda: alert(), state="disabled")
    menu2.add_command(label="Copier", command= lambda: alert(), state="disabled")
    menu2.add_command(label="Coller", command= lambda: alert(), state="disabled")
    menubar.add_cascade(label="Editer", menu=menu2)

    # Menu Aide
    menu3 = tk.Menu(menubar, tearoff=0)
    menu3.add_command(label="A propos", command= lambda: alert(), state="disabled")
    menubar.add_cascade(label="Aide", menu=menu3)
    
    root.configure(menu=menubar)

Menubar(root)

root.mainloop()