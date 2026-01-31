from product import Product

# Fonction de traitement pour les produits de type "Amalgame"
def Amalgame(ref, origin):
    """
    Gère les produits en amalgame (plusieurs poses sur une même planche).
    Cette fonction simplifiée délègue une grande partie de la configuration technique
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
    
# ref_exa = "AMALA2 - 21-350 CM-PSTR-QRV-RAIN-PRED-DECOR-COUPE FOR-OFF-J6"
# ref_exa = "AMALA4 - 16-300 CB-PSTR-QRV-DECOR-DECORT-COUPE POSE-OFF-J6"
# ref_exa = "AMALA4 - 9a-135 OFF RECY GRIS-QR-PLIAGE-PRED-COUPE POSE-OFF-J6"
# ref_exa = "AMALA3 - 5a-135 CB-QR-PRED-COUPE POSE-OFF-J6"
# ref_exa = "AMALA1 - 7a-135 CB-QRV-PLIAGE-COUPE POSE-OFF-J6"
# ref_exa = "AMALGAMBOARD-210X297-300G-GLOSS-QFRONT-FLAT-0CREASE-NOPERFO-0LINE-A4_FORMAT-NOTOOL_CUTTING-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2"
# ref_exa = "AMALGAMBOARD-297X420-135G-GLOSS-QFRONT-FOLDED-0CREASE-NOPERFO-0LINE-CUSTOM_CUT-NOTOOL_CUTTING-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2"
# ref_exa = "AMALGAMBOARD-420X600-350G-MAT-QFRONT-FLAT-PARALEL_CREASE-NOPERFO-0LINE-A2_FORMAT-NOTOOL_CUTTING-UV_SELECT-GLOSS-FRONT-COATED-MAT-FRONT"
# url = Amalgame(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")
