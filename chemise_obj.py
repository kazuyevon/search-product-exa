from product import Product

# Fonction de traitement pour les produits de type "Chemise" (Chemises à rabats / Pochettes à dessins)
def Chemise(ref, origin):
    """
    Gère la configuration des chemises à rabats (2 ou 3 volets).
    Comme pour les amalgames ou calendriers, la complexité technique (nombre de volets, 
    encoches, rainurages) est gérée via la méthode get_list_fp_page de la classe Product.
    """
    if origin == "exa" or origin == "ing":
        product = Product(ref, origin)
        len_normal = 4
        family = product.get_family()
    
        product.set_url_family(family)
        product.set_objectID(family)
        product.set_selection_objectID()
        
        # Récupération de la configuration complexe (FP Page) 
        # qui contient les spécificités des rabats et rainurages.
        product.set_selection_fp_page(product.get_list_fp_page(family, ""))

        # Validation de la configuration technique
        if product.get_url_family() == ""\
            or product.get_selection_fp_page() is None:
            return None, None, product.get_error_log()
        
        # Construction de l'URL avec les sélections techniques injectées après le '#'
        product.set_url_product(
            product.get_url_exa() + product.get_url_family() + "?"
            + product.get_selection_objectID()
            + "#" 
            + product.get_selection_fp_page()
            )

        return product.get_url_product(), None

# ref_exa = "CHA4-2V-350 CB-PBR-QR-CH2VDREH-OFF-J5"
# ref_exa = "CHA4-2V-350 CM-PMR-QR-UVR-CH2VDREH-OFF-J5"
# ref_exa = "CHA4-2V-AF-350 CB-PBR-QR-CH2VDRAFEH-OFF-J5"
# ref_exa = "CHA4-2V-IT-350 CB-PBR-QR-CH2VDRITEH-OFF-J5"
# ref_exa = "PRESFOLDER-2FLAPS_FOLDER-210X297-350G-MAT-PORT-1P-QFRONT-2CREASE-5MM-NOWINDOW-NOSLOT-NOPOCKET_CARD-NOTRI_POCKET-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# url = Chemise(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")