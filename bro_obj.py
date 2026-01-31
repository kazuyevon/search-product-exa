from product import Product

# Fonction de traitement pour les produits de type "Brochure" (Brochures agrafées / Piqué métal)
def Brochure(ref, origin):
    """
    Gère la configuration des brochures agrafées.
    Analyse le format, l'orientation (Portrait/Paysage), le papier intérieur
    et la présence éventuelle d'une couverture spécifique.
    """
    product = Product(ref, origin)

    len_normal_exa = 11
    len_normal_ing = 21
    family = product.get_family()
    product.get_list_selection_field_size(family)
    
    # Classification par défaut en FAMILY-CLASSIC
    product.set_url_family(family + "-CLASSIC")
    product.set_objectID(family + "-CLASSIC")
    product.set_selection_objectID()

    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
    if product.get_origin_product() == "exa":
        # Détermination de l'orientation (GC = Grand Côté / Portrait, PC = Petit Côté / Paysage)
        if product.get_ref_exa_split()[5] == "GC":
            product.set_selection_orientation("Portrait")
        elif product.get_ref_exa_split()[5] == "PC":
            product.set_selection_orientation("Landscape")

        # Extraction de la taille et du support intérieur
        size = product.get_ref_exa_split()[0][2:len(product.get_ref_exa_split()[0])]
        trad_size  = product.get_trad_size_br(size)
        product.set_size(trad_size)
        product.set_substrate(product.get_ref_exa_split()[2])

        # Gestion de la couverture (présente si "+" est dans la référence)
        if "+" not in product.get_ref_exa():
            product.set_selection_cover("None") # Autocouverture (même papier que l'intérieur)
        else:
            product.set_selection_cover("Yes") # Couverture spécifique
            product.set_selection_cover_substrate(product.get_ref_exa_split()[7])
        
        # Analyse des options de finition de la couverture selon la longueur de la référence
        if product.get_len_ref_exa() == len_normal_exa:
            if product.get_ref_exa_split()[8] in product.get_trad_list_color():
                product.set_selection_cover_print_color(product.get_ref_exa_split()[8])    
        elif product.get_len_ref_exa() == len_normal_exa + 1:
            product.set_selection_cover_lamination(product.get_ref_exa_split()[9])
            product.set_selection_cover_print_color(product.get_ref_exa_split()[8]) 
            
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
    if product.get_origin_product() == "ing":
        # Mapping de l'orientation ING vers Exaprint
        if product.get_ref_exa_split()[4] == "PORT":
            product.set_selection_orientation("Portrait")
        elif product.get_ref_exa_split()[4] == "LAND":
            product.set_selection_orientation("Landscape")
        elif product.get_ref_exa_split()[4] == "NOOR":
            product.set_selection_orientation("Portrait") # Par défaut pour les formats carrés
            
        size = product.get_ref_exa_split()[1]
        trad_size  = product.get_trad_size_br(size)
        product.set_size(trad_size)
        product.set_substrate("-".join(product.get_ref_exa_split()[2:4]))
        
        # Gestion de la couverture ING
        if "4P_COVER" not in product.get_ref_exa():
            product.set_selection_cover("None")
        else:
            product.set_selection_cover("Yes")
            product.set_selection_cover_substrate("-".join(product.get_ref_exa_split()[9:11]))
            product.set_selection_cover_print_color(product.get_ref_exa_split()[11])
            product.set_selection_cover_lamination("-".join(product.get_ref_exa_split()[15:18]))

    # Finalisation des sélections techniques
    product.set_selection_size()
    product.set_selection_substrate()
    product.set_selection_number_sides()
    product.set_selection_cover_special_finishing("No finish")

    # Validation de la configuration complète
    if product.get_selection_size() == ""\
        or (product.get_selection_cover() == "" if ("+ 4p" in product.get_ref_exa() or "4P_COVER" in product.get_ref_exa()) else "")\
        or (product.get_selection_cover_print_color() == "" if ("+ 4p" in product.get_ref_exa() or "4P_COVER" in product.get_ref_exa()) else "")\
        or product.get_selection_orientation() == ""\
        or (product.get_selection_cover_substrate() == "" if ("+ 4p" in product.get_ref_exa() or "4P_COVER" in product.get_ref_exa()) else "")\
        or (product.get_selection_cover_lamination() == "" if ("PMR" in product.get_ref_exa() or "PBR" in product.get_ref_exa() or "PSTR" in product.get_ref_exa() or "COATED-MAT" in product.get_ref_exa() or "COATED-GLOSS" in product.get_ref_exa() or "COATED-SOFTTOUCH" in product.get_ref_exa() or "3D_SELECT-GLOSS" in product.get_ref_exa() or "UV_SELECT" in product.get_ref_exa()) else "")\
        or product.get_selection_number_sides() == ""\
        or product.get_selection_substrate() == "":
        return None, None, product.get_error_log()

    # --- CONSTRUCTION DE L'URL FINALE ---
    product.set_url_product(
        product.get_url_exa() + product.get_url_family() + "?"
        + product.get_selection_objectID()
        + "#selection:"
        + product.get_selection_size()
        + product.get_selection_cover()
        + product.get_selection_cover_print_color()
        + product.get_selection_orientation()
        + product.get_selection_cover_substrate()
        + product.get_selection_cover_lamination()
        + product.get_selection_number_sides()
        + product.get_selection_substrate()
        + product.get_selection_cover_special_finishing()
        + "&Certificate=Sans"
        )

    return product.get_url_product(), product.get_url_family()

# ref_exa = "BRA4-48p-135 CB-QRV-PIQ-GC-OFF-J5"
# ref_exa = "BRA5-68 p-135 CB-QRV-PIQ-PC-OFF-J5"
# ref_exa = "BRA4-48p-135 CB-QRV-PIQ-GC-+ 4p-250 CB-QRV-OFF-J5"
# ref_exa = "BRA4-48p-135 CB-QRV-PIQ-GC-+ 4p-250 CB-QRV-PMR-OFF-J5"
# ref_exa = "BR21x21-48p-135 CB-QRV-PIQ-GC-+ 4p-300 CB-QRV-PSTR-OFF-J5"
# ref_exa = "BRA5-48p-135 CB-QRV-PIQ-GC-+ 4p-300 CB-UV3DR-QRV-PSTR-OFF-J5" #Ne sait pas comment l'écrire
# ref_exa = "BR15x15-48p-135 CB-QRV-PIQ-GC-+ 4p-300 CB-QRV-PSTR-OFF-J5"
# ref_exa = "BRB6-48p-135 CB-QRV-PIQ-GC-+ 4p-300 CB-QRV-PSR-OFF-J5"
# ref_exa = "BRSTAPLE-148X148-135G-GLOSS-NOOR-QBOTH-8P-WITHCOVER-4P_COVER-300G-GLOSS-QBOTH-STAPLE-1CREASE-0LINE-COATED-GLOSS-COVER_OUTER_PAGES-COVER_NOFINISH2-COVER_NOEFFECT2-COVER_NOPAGE2"
# url = Brochure(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")