from product import Product

# Fonction de traitement pour les produits de type "Banner" (Bannières X et L)
def Banner(ref, origin):
    """
    Gère les supports de type X-Banner et L-Banner.
    Analyse les dimensions, les types de structures (Classic, Extérieur, Bois)
    et les options de rechargement ou de finitions.
    """
    product = Product(ref.upper(), origin) # Normalisation en majuscules (ex: "BOiS" -> "BOIS")
    len_normal = 5
    family = product.get_family()
    
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
    if product.get_origin_product() == "exa":
        product.get_list_selection_field_size(family)
        # Extraction et traduction de la taille spécifique aux rollups/bannières
        product.set_size(product.get_trad_size_roll(product.get_ref_exa_split()[0].replace(" ","").replace("XBAN", "").replace("LBAN","")))
        product.set_selection_produit()
        
        # Définition du support (matière)
        product.set_support(product.get_ref_exa_split()[1])
        product.set_selection_support()
        
        # Détermination de la sous-famille selon la structure
        if "EXT" in product.get_ref_exa():
            product.set_url_family(family + "-EXT")
            product.set_objectID(family + "-EXT")
        elif "BOIS" in product.get_ref_exa():
            product.set_url_family(family + "-BOIS")
            product.set_objectID(family + "-BOIS")
        else:
            product.set_url_family(family + "-CLASSIC")
            product.set_objectID(family + "-CLASSIC")
        
        product.set_selection_objectID()

        # CAS 1 : Référence standard (Taille + Support + Impression + ...)
        if  product.get_len_ref_exa() == len_normal:
            product.set_impression(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_impression()
            product.set_element("Structure + visuel")
            product.set_selection_element()
            
        # CAS 2 : Référence avec Recharge seule
        elif product.get_len_ref_exa() == len_normal + 1 and "RECHARGE" in product.get_ref_exa():
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_impression():
                product.set_impression(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_impression()

        # CAS 3 : Options spécifiques (ex: Baguette métallique pour L-Banner Bois)
        elif product.get_len_ref_exa() == len_normal + 2:
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_impression():
                product.set_impression(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_impression()

            if "RECHARGE" in product.get_ref_exa():
                product.set_element("Recharge seule")
            else:
                product.set_element("Structure + visuel")
            product.set_selection_element()
            
            if "BAGMETAL" in product.get_ref_exa():
                product.set_finition("Baguette métallique haut et bas")
                product.set_selection_finition()

        # CAS 4 : Finition complexe + Option Baguette
        elif product.get_len_ref_exa() == len_normal + 3:
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_impression():
                product.set_impression(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_impression()
                product.set_lamination(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_lamination("&Vernis+sélectif=")
            
            if "RECHARGE" in product.get_ref_exa():
                product.set_element("Recharge seule")
            else:
                product.set_element("Structure + visuel")
            product.set_selection_element()
            
            if "BAGMETAL" in product.get_ref_exa():
                product.set_finition("Baguette métallique haut et bas")
                product.set_selection_finition()

    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
    if product.get_origin_product() == "ing":
        product.get_list_selection_field_size(family)
        size = product.get_ref_exa_split()[1]
        product.set_size(product.get_trad_size_roll(size))
        product.set_selection_produit()
        
        # Distinction X-Banner (Extérieur ou Classic) et L-Banner
        if "BANNER_X" in product.get_ref_exa() and "500G-PVC" in product.get_ref_exa():
            product.set_url_family(family + "-EXT")
            product.set_objectID(family + "-EXT")
            product.set_support(product.get_ref_exa_paper())
            product.set_selection_support()
        elif "BANNER_X" in product.get_ref_exa():
            product.set_url_family(family + "-CLASSIC")
            product.set_objectID(family + "-CLASSIC")
            product.set_support(product.get_ref_exa_paper())
            product.set_selection_support()
        elif "BANNER_L" in product.get_ref_exa() and "500G-BAN_PVC_B1" in product.get_ref_exa():
            product.set_url_family(family + "-CLASSIC")
            product.set_objectID(family + "-CLASSIC")
            product.set_support("510G-BAN_PVC_B1")
            product.set_selection_support()
        
        product.set_selection_objectID()
        product.set_impression(product.get_ref_exa_split()[4])
        product.set_selection_impression()
        
        # Choix entre kit complet ou visuel seul
        if "PRINTING_SUPPORT_SYSTEM" in product.get_ref_exa():
            product.set_element("Structure + visuel")
            product.set_selection_element()
        elif "PRINTING_SUPPORT_ONLY" in product.get_ref_exa():
            product.set_element("Recharge seule")
            product.set_selection_element()

    # --- CONSTRUCTION DE L'URL FINALE ---
    product.set_url_product(
        product.get_url_exa() 
        + product.get_url_family() 
        + "?"
        + product.get_selection_objectID()
        + "#selection:" 
        + product.get_selection_produit()
        + product.get_selection_element()
        + (product.get_selection_finition() if "BAGMETAL" in product.get_ref_exa() else "")
        + product.get_selection_support()
        + (product.get_selection_lamination() if "UVR" in product.get_ref_exa() else "")
        + product.get_selection_impression()
        )

    return product.get_url_product(), None

# ref_exa = "XBAN160-PVC DOSGRIS-QR-NUM-J5" # 5
# ref_exa = "XBAN180-280 DOS GRIS-QR-RECHARGE-NUM-J5" # 6
# ref_exa = "XBAN200-280 DOS GRIS-QR-RECHARGE-NUM-J5" # 6
# ref_exa = "XBAN160EXT-500 BACHE-QR-RECHARGE-NUM-J5" # 6
# ref_exa = "LBAN200-510 BACHE-QR-NUM-J5" # 5
# ref_exa = "LBANBOiS-JETUP BC-QR-UVR-BAGMETAL-BOIS-NUM-J5" # 8
# ref_exa = "LBANBOiS-JETUP BC-QR 3FLUOR-BAGMETAL-RECHARGE-NUM-J5" # 7
# ref_exa = "LBANBOiS-JETUP BC-QR 4FLUOR-BAGMETAL-BOIS-NUM-J5"# 7
# ref_exa = "BANNER_X-600X1600-195U-PVC_GREYBACK-QFRONT-PRINTING_SUPPORT_SYSTEM-CARRY_BAG"
# ref_exa = "BANNER_X-600X1600-195U-PVC_GREYBACK-QFRONT-PRINTING_SUPPORT_ONLY-NOACCESSORY"
# ref_exa = "BANNER_X-700X1800-280G-POLYESTER_BLACKBACKM1-QFRONT-PRINTING_SUPPORT_SYSTEM-CARRY_BAG"
# ref_exa = "BANNER_X_ECO-600X1600-195U-PVC_GREYBACK-QFRONT-PRINTING_SUPPORT_SYSTEM-CARRY_BAG"
# ref_exa = "BANNER_L-800X2000-500G-BAN_PVC_B1-QFRONT-PRINTING_SUPPORT_SYSTEM-CARRY_BAG"

# url = Banner(ref_exa, "exa")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")