from product import Product

# Fonction de traitement pour les produits de type "Tampon"
def Tampon(ref, origin):
    """
    Gère la configuration des tampons encreurs, recharges, encriers et plaques de texte.
    La configuration technique est déléguée à la classe Product via la méthode get_list_fp_page.
    """
    product = Product(ref, origin)
    len_normal = 4
    
    # Traitement commun pour les origines EXA et ING
    if product.get_origin_product() == "exa" or product.get_origin_product() == "ing":
        family = product.get_family()
    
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
            product.get_url_exa() + product.get_url_family() + "?"
            + product.get_selection_objectID()
            + "#" 
            + product.get_selection_fp_page()
            )

        return product.get_url_product(), None

# ref_exa = "TAMPON PLASTIQUE-P20-NOIR-J3" # tampon
# ref_exa = "TAMPON PLASTIQUE-E20-NOIR-J3" # recharge
# ref_exa = "TAMPON PLASTIQUE-PL13x36-J3" # plaque
# ref_exa = "TAMPON METAL-CL2100-VERT-J3" # tampon
# ref_exa = "TAMPON METAL-E2100-VERT-J3" # recharge
# ref_exa = "TAMPON BOIS-M16-J1" # tampon
# ref_exa = "BOUTEILLE-EBCLASS-NOIR-J3"
# ref_exa = "ENCREUR-E9x16-VERT-J1"
# ref_exa = "TAMPON EOS-EOS40-BLEU-J5" # tampon
# ref_exa = "TAMPON DATEUR-2160RL-NE-J3" # tampon
# ref_exa = "REFILL_STAMP-B6_METAL-NOBOX-RED_INK-NOVISUAL-INK_PAD" # tampon

# url = Tampon(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")