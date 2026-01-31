from product import Product
import colored

color_white = colored.fg("white")
color_black = colored.fg("black")
color_red = colored.fg("light_red")
color_green = colored.fg("light_green")

# Fonction de traitement pour les produits de type "Affiche"
def Affiche(ref, origin):
    """
    Analyse les références d'affiches (standard, grand format, urbain) et construit l'URL Exaprint correspondante.
    Elle gère les formats 'Petit', 'Grand' et 'Urban' selon les dimensions et les types de papier.
    """
    product = Product(ref, origin)
    len_normal = 5
    family = product.get_family()
    product.get_list_selection_field_size(family)
    
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
    if product.get_origin_product() == "exa":
        # Papier spécifique pour la catégorie URBAN
        list_paper_urban = ["150 DM", "120g REH BLEU"]
    
        # Extraction du support, de la couleur et de la taille depuis la référence EXA
        product.set_substrate(product.get_ref_exa_split()[1])
        product.set_selection_substrate()
        product.set_color(product.get_ref_exa_split()[2])
        product.set_selection_color()
        
        # Gestion spécifique de la taille pour A3/A2 ou formats personnalisés
        if "A3" in product.get_ref_exa() or "A2" in product.get_ref_exa():
            size = product.get_ref_exa_split()[0][3:len(product.get_ref_exa_split()[0])]
            product.set_size(size)
        else:
            size = product.get_ref_exa_split()[0][3:len(product.get_ref_exa_split()[0])]
            trad_size = product.get_trad_size(size)
            product.set_size(trad_size)
            
        product.set_selection_size() # Récupère l'ID de dimension technique
        
        # Détermination de la sous-famille (PETIT, GRAND ou URBAN)
        if "A3" in product.get_ref_exa() or "35x50" in product.get_ref_exa() or "A2" in product.get_ref_exa():
            product.set_url_family(family + "-PETIT")
            product.set_objectID(family + "-PETIT")
            product.set_selection_folding("None") # Pas de pliage pour les petites affiches

        # Cas des affiches Grand Format (standard)
        elif "50x70" in product.get_ref_exa() or "60x80" in product.get_ref_exa() or "70x100" in product.get_ref_exa() or ("80x120" in product.get_ref_exa() and product.get_substrate() not in list_paper_urban) or "89x128" in product.get_ref_exa() or ("120x160" in product.get_ref_exa() and product.get_substrate() not in list_paper_urban):
            product.set_url_family(family + "-GRAND")
            product.set_objectID(family + "-GRAND")

        # Cas des affiches URBAINES (Abribus, métro, 4x3)
        elif "80x120" in product.get_ref_exa() or "120x160" in product.get_ref_exa() or "120x176" in product.get_ref_exa() or "240x160" in product.get_ref_exa() or "320x240" in product.get_ref_exa() or "4x3" in product.get_ref_exa():
            product.set_url_family(family + "-URBAN")
            product.set_objectID(family + "-URBAN")
        product.set_selection_objectID()

        # Vérification si tous les champs requis sont remplis
        if product.get_selection_size() == ""\
            or product.get_selection_substrate() == ""\
            or product.get_selection_color() == "":
            return None, None, product.get_error_log()
        

    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
    elif product.get_origin_product() == "ing":
        list_paper_urban = ["150G-MAT", "120G-BLUEBACK_AFF"]
        
        # Vérification du conditionnement spécifique aux affiches ING (en morceaux)
        if not any(piece in product.get_ref_exa() for piece in ["ONEPIECE", "2PIECES", "4PIECES", "6PIECES", "8PIECES"]):
            error_log = f"{color_red}Erreur de type de conditionnement, un morceau, 2 morceaux, 4 morceaux,  6 morceaux ou 8 morceaux.{color_black}\n"
            product.add_error_log(error_log)
            return None, None, product.get_error_log()
            
        # Extraction du support (papier)
        product.set_substrate("-".join(product.get_ref_exa_split()[2:4]))
        product.set_selection_substrate()
        
        # Extraction de la colorimétrie
        product.set_color(product.get_ref_exa_split()[6])
        product.set_selection_color()
        
        # Traduction du format ING en format Exaprint
        size = product.get_ref_exa_split()[1]
        trad_size = product.get_trad_size(size)
        product.set_size(trad_size)
        product.set_selection_size()
        
        # Détermination de la sous-famille ING
        if size in ["297X420", "350X500", "420X594"]:
            product.set_url_family(family + "-PETIT")
            product.set_objectID(family + "-PETIT")
            product.set_selection_folding("None")

        elif (size in ["500X700", "600X800", "700X1000","800X1200"] and product.get_substrate() not in list_paper_urban) or size in ["895X1280"] in product.get_ref_exa() or (size in ["1200X1600"] and product.get_substrate() not in list_paper_urban):
            product.set_url_family(family + "-GRAND")
            product.set_objectID(family + "-GRAND")

        elif size in ["800X1200", "1200X1600", "1200X1760", "1600X2400", "2400X3200", "3000X4000"]:
            product.set_url_family(family + "-URBAN")
            product.set_objectID(family + "-URBAN")
        product.set_selection_objectID()


        if product.get_selection_size() == ""\
            or product.get_selection_substrate() == ""\
            or product.get_selection_color() == "":
            return None, None, product.get_error_log()

    # --- CONSTRUCTION DE L'URL FINALE ---
    product.set_url_product(
        product.get_url_exa() + product.get_url_family() + "?"
        + product.get_selection_objectID()
        + "#selection:" 
        + product.get_selection_size()
        + product.get_selection_substrate()
        + product.get_selection_color()
        + product.get_selection_folding()
        + "&Certificate=Sans"
        )

    return product.get_url_product(), product.get_url_family()

# ref_exa = "AFFA3-135 CB-QR-NUM-J2"
# ref_exa = "AFF35x50-170 CB-QR-OFF-J2"
# ref_exa = "AFF60x80-170 CB-QR-OFF-J2"
# ref_exa = "AFF80x120-135 DM-QR-NUM-J2"
# ref_exa = "AFF80x120-150 DM-QR-NUM-J2"
# ref_exa = "AFF4x3-120g REH BLEU-QR-NUM-J3"
# ref_exa = "POSTER-800X1200-135G-MAT-PORT-1P-QFRONT-ONEPIECE-NOFINISH-NOEFFECT-NOPAGE"
# ref_exa = "POSTER-700X1000-115G-BLUEBACK_AFF-PORT-1P-QFRONT-ONEPIECE-NOFINISH-NOEFFECT-NOPAGE"
# ref_exa = "POSTER-700X1000-115G-BLUEBACK_AFF-PORT-1P-QFRONT-ONEA1A4CROSSFOLDPACKPIECE-NOFINISH-NOEFFECT-NOPAGE"
# ref_exa = "POSTER-2400X3200-150G-MAT-LAND-1P-QFRONT-4PIECES-NOFINISH-NOEFFECT-NOPAGE"
# url = Affiche(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")
