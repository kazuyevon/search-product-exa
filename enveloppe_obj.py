from product import Product

# Fonction de traitement pour les produits de type "Enveloppe" (Enveloppes et Pochettes)
def Enveloppe(ref, origin):
    """
    Gère la configuration des enveloppes et pochettes (avec ou sans fenêtre).
    Comme pour les chemises ou amalgames, les spécificités techniques (format, type de fenêtre,
    bande de protection) sont récupérées via la méthode get_list_fp_page de la classe Product.
    """
    product = Product(ref, origin)
    if product.get_origin_product() == "exa" or product.get_origin_product() == "ing":
        len_normal = 4
        family = product.get_family()
    
        product.set_url_family(family)
        product.set_objectID(family)
        product.set_selection_objectID()
        
        # Récupération de la configuration technique complexe (FP Page) 
        # Injectée directement dans l'URL après le '#'
        product.set_selection_fp_page(product.get_list_fp_page(family, ""))

        # Validation de la configuration
        if product.get_url_family() == ""\
            or product.get_selection_fp_page() == "":
            return None, None, product.get_error_log()
        
        # Construction de l'URL finale
        product.set_url_product(
            product.get_url_exa() + product.get_url_family() + "?"
            + product.get_selection_objectID()
            + "#" 
            + product.get_selection_fp_page()
            )

        return product.get_url_product(), None

# ref_exa = "ENV DL-90 ERA-1CR-SF-GC-NUM-J5"
# ref_exa = "POCH 22,9x32,4-90 OFF-2CR-SF-PC-NUMOFF-J3"
# ref_exa = "ENV DL -80 OFF ECOLABEL-QR-AF45-GC-NUMOFF-J3"
# ref_exa = "ENVSSIMP 16,5x16,5-120 EXTBLC-SF-NUMOFF-J3"
# ref_exa = "ENVELEC 11,4x16,2-80 RECY BULLE-1CR-SF-GC-OFF-J4"
# ref_exa = "ENV-110X220-90G-RECYCLED_ERA-LAND-PANTFRONT_FRONTSIDE-PRESET_INSIDE-NOWINDOW-SELF_GLUING_STRIP"
# url = Enveloppe(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")