from product import Product

# Fonction de traitement pour les produits de type "Brochure Spirale" (Reliure Wire-O)
def BrochureSpirale(ref, origin):
    """
    Gère les brochures avec reliure spirale (Wire-O).
    Comme pour les amalgames, la configuration technique est déléguée
    à la classe Product via la méthode get_list_fp_page.
    """
    product = Product(ref, origin)
    len_normal = 4
    family = product.get_family()
    
    # Traitement commun pour les origines EXA et ING
    if product.get_origin_product() == "exa" or product.get_origin_product() == "ing":
        product.set_url_family(family)
        product.set_objectID(family)
        product.set_selection_objectID()
        
        # Récupération de la configuration spécifique (page de sélection technique)
        product.set_selection_fp_page(product.get_list_fp_page(family, ""))

        # Vérification de la validité de la configuration
        if product.get_url_family() == ""\
            or product.get_selection_fp_page() is None:
            return None, None, product.get_error_log()
        
        # Construction de l'URL finale avec les paramètres de sélection
        product.set_url_product(
            product.get_url_exa() + product.get_url_family() 
            + "?"
            + product.get_selection_objectID()
            + "#" 
            + product.get_selection_fp_page()
            )

        return product.get_url_product(), None
    
# ref_exa = "BRA4 WIREO-8p-135 CB-QRV-WIR O-PC-+ 4p-300 CB-QRV-METAL BLC-OFF-J7"
# ref_exa = "BRA5 WIREO-28p-135 DM-QRV-WIR O-PC-+ 4p-300 DM-QRV-METAL BLC-OFF-J7"
# ref_exa = "BRSPIR-210X297-135G-GLOSS-LAND-QBOTH-28P-INNER_NOFINISH-INNER_NOEFFECT-INNER_NOPAGE-WITHCOVER-4P_COVER-300G-SATIN-QBOTH-SPIRAL_WHITE-0LINE-0CREASE-COVER_NOFINISH-COVER_NOEFFECT-COVER_NOPAGE"

# url = BrochureSpirale(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")
