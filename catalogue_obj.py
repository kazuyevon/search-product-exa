from product import Product

# Fonction de traitement pour les produits de type "Catalogue" (Dos carré collé / PUR)
def Catalogue(ref, origin):
    """
    Gère la configuration des catalogues et brochures épaisses.
    Analyse le format, l'orientation (Portrait/Paysage), le papier intérieur
    et les options spécifiques de la couverture (pelliculage, grammage).
    """
    product = Product(ref, origin)

    len_normal_exa = 11
    family = product.get_family()
    product.get_list_selection_field_size(family)
    
    # Classification par défaut en FAMILY-DOS-CLASSIC
    product.set_url_family(family + "-DOS" + "-CLASSIC")
    product.set_objectID(family + "-DOS" + "-CLASSIC")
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

        # Gestion de la couverture
        if "+" not in product.get_ref_exa():
            product.set_selection_cover("None") # Sans couverture
        else:
            product.set_selection_cover("Yes") # Couverture spécifique
            product.set_selection_cover_substrate(product.get_ref_exa_split()[7])
            
        # Analyse des options de finition de la couverture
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
            product.set_selection_orientation("Portrait")
            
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
            product.set_selection_cover_lamination("-".join(product.get_ref_exa_split()[13:16]))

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

# ref_exa = "BRA4-48p-135 CB-QRV-DOS-GC-+ 4p-300 CB-QRV-PMR-OFF-J4"
# ref_exa = "BRA4-48p-135 CB-QRV-DOS-PC-+ 4p-300 CB-QRV-PMR-OFF-J4"
# ref_exa = "PERFECTBIND-210X297-135G-GLOSS-PORT-QBOTH-48P-WITHCOVER-4P_COVER-300G-GLOSS-QBOTH-PERFECT-COATED-MAT-COVER_OUTER_PAGES-COVER_NOFINISH2-COVER_NOEFFECT2-COVER_NOPAGE2"
# url = Catalogue(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")