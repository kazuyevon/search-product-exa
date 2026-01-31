from product import Product

# Fonction de traitement pour les produits de type "Roll-up" et structures d'exposition
def Rollup(ref, origin):
    """
    Gère la configuration des Roll-ups, X-banners et totems.
    Distingue la commande d'une structure complète (structure + visuel) 
    de celle d'une simple recharge (visuel seul).
    """
    product = Product(ref, origin)
    len_normal = 5
    
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
    if product.get_origin_product() == "exa":
        family = product.get_family()
        product.get_list_selection_field_size(family)
        
        # Extraction du format depuis la référence
        size = product.get_ref_exa_split()[0].replace(" ","").replace("ROLL", "").replace("ECO","")
        trad_size = product.get_trad_size_roll(size)
        product.set_size(trad_size)
        product.set_selection_produit()
        
        support = product.get_ref_exa_split()[1]
        product.set_support(support)
        product.set_selection_support()
        
        # Dispatching vers les sous-familles selon la gamme (ECO, XXL, MINI, etc.)
        if "ECO" in product.get_ref_exa():
            product.set_url_family(family + "-ECO")
            product.set_objectID(family + "-ECO")
        elif " HT " in product.get_ref_exa():
            product.set_url_family(family + "-HAUT")
            product.set_objectID(family + "-HAUT")
        elif "198" in product.get_ref_exa() or "200x250" in product.get_ref_exa() or "200x300" in product.get_ref_exa():
            product.set_url_family(family + "-XXL")
            product.set_objectID(family + "-XXL")
        elif "A3" in product.get_ref_exa() or "A4" in product.get_ref_exa():
            product.set_url_family(family + "-MINI")
            product.set_objectID(family + "-MINI")
        elif "CARTON" in product.get_ref_exa():
            product.set_url_family(family + "-CARTON")
            product.set_objectID(family + "-CARTON")
        elif "EXT" in product.get_ref_exa():
            product.set_url_family(family + "-EXT")
            product.set_objectID(family + "-EXT")
        elif "DBLE" in product.get_ref_exa():
            product.set_url_family(family + "-DOUBLE")
            product.set_objectID(family + "-DOUBLE")
        elif "EVOL" in product.get_ref_exa():
            product.set_url_family(family + "-DESIGN")
            product.set_objectID(family + "-DESIGN")
        else:
            product.set_url_family(family + "-CLASSIC")
            product.set_objectID(family + "-CLASSIC")
        
        product.set_selection_objectID()

        # Détermination de la présence de la structure
        if "RECHARGE" in product.get_ref_exa():
            product.set_element("Recharge seule")
        else:
            product.set_element("Structure + visuel")
        product.set_selection_element()
        
        # Analyse de la colorimétrie et des finitions (EXA)
        if  product.get_len_ref_exa() == len_normal: # pas de finition mais recharge
            product.set_impression(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_impression()
            
        elif product.get_len_ref_exa() == len_normal + 1: #finition
            # vérifie que la colorimétrie est toujurs à la bonne place (3)
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_impression():
                # alors sans finition
                product.set_impression(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_impression()
                #doit vérifier le pourquoi de plus long qu'un simple flyer
            # Vérifie si il y a une finition
            elif product.get_ref_exa_split()[len_normal-2] in product.get_trad_list_impression(): # finition toujours placée avant la colorimétrie
                # il y a une finition
                product.set_impression(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_impression()
                # product.set_lamination(product.get_ref_exa_split()[len_normal-3]) # Sous entendu dans le produit
                # product.set_selection_lamination() # Sous entendu dans le produit

        elif product.get_len_ref_exa() == len_normal + 2: #finition ou perfo ou accroche porte avec autre chose
            #détermine si colorimétrie au même endroit alors autre, pas de perfo ou coins dans le catalogue
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_impression():
                product.set_impression(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_impression()
            # determine si finition à la place de colorimétrie
            elif product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_lamination():
                product.set_impression(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_impression()
                # product.set_lamination(product.get_ref_exa_split()[len_normal-3]) # Sous entendu dans le produit
                # product.set_selection_lamination() # Sous entendu dans le produit

        elif product.get_len_ref_exa() == len_normal + 3: #finition
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_impression():
                product.set_impression(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_impression()
            # determine si finition à la place de colorimétrie
            elif product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_lamination():
                product.set_impression(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_impression()
                # product.set_lamination(product.get_ref_exa_split()[len_normal-3]) # Sous entendu dans le produit
                # product.set_selection_lamination() # Sous entendu dans le produit
    
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
    elif product.get_origin_product() == "ing":
        family = product.get_family()
        product.get_list_selection_field_size(family)
        
        # Extraction du format depuis la référence
        size = product.get_ref_exa_split()[2]
        trad_size = product.get_trad_size_roll(size)
        product.set_size(trad_size)
        product.set_selection_produit()
        
        # Extraction du support depuis la référence
        support = "-".join(product.get_ref_exa_split()[3:5])
        product.set_support(support)
        product.set_selection_support()
        
        # Classification des gammes ING
        if "DISCOUNT" in product.get_ref_exa():
            product.set_url_family(family + "-ECO")
            product.set_objectID(family + "-ECO")
        elif"PREMIUM" in product.get_ref_exa():
            product.set_url_family(family + "-HAUT")
            product.set_objectID(family + "-HAUT")
        elif "XXL" in product.get_ref_exa():
            product.set_url_family(family + "-XXL")
            product.set_objectID(family + "-XXL")
        elif "MINI" in product.get_ref_exa():
            product.set_url_family(family + "-MINI")
            product.set_objectID(family + "-MINI")
        elif "CARDBOARD" in product.get_ref_exa():
            product.set_url_family(family + "-CARTON")
            product.set_objectID(family + "-CARTON")
        elif "OUTDOOR" in product.get_ref_exa():
            product.set_url_family(family + "-EXT")
            product.set_objectID(family + "-EXT")
        elif "DOUBLE" in product.get_ref_exa():
            product.set_url_family(family + "-DOUBLE")
            product.set_objectID(family + "-DOUBLE")
        elif "DESIGN" in product.get_ref_exa() or "2ROLLS" in product.get_ref_exa() :
            product.set_url_family(family + "-DESIGN")
            product.set_objectID(family + "-DESIGN")
        else:
            product.set_url_family(family + "-CLASSIC")
            product.set_objectID(family + "-CLASSIC")
        
        product.set_selection_objectID()

        # Détermination de la structure (ING)
        if "PRINTING_SUPPORT_ONLY" in product.get_ref_exa():
            product.set_element("Recharge seule")
        else:
            product.set_element("Structure + visuel")
        product.set_selection_element()
        
        # Gestion de l'impression (Visuels identiques ou différents)
        if "SAME_VISUAL" in product.get_ref_exa() or "2DIFF_VISUAL" in product.get_ref_exa():
            impression = "-".join(product.get_ref_exa_split()[6:8])
            product.set_impression(impression)
        else:
            impression = product.get_ref_exa_split()[6]
            product.set_impression(impression)
        product.set_selection_impression()
            
        


    # --- FINALISATION DE L'URL ---
    if product.get_selection_produit() == ""\
        or product.get_selection_element() == ""\
        or product.get_selection_support() == ""\
        or product.get_selection_impression() == "":
        return None, None, product.get_error_log()
    

    product.set_url_product(
        product.get_url_exa() + product.get_url_family() + "?"
        + product.get_selection_objectID()
        + "#selection:" 
        + product.get_selection_produit() # Contient le produit et les dimensions
        + product.get_selection_element() # Structure ou Recharge
        + product.get_selection_support()
        + product.get_selection_impression()
        # + (product.get_selection_lamination() if "PMR" in product.get_ref_exa() else "") # Sous entendu dans le produit
        )

    return product.get_url_product(), None
# 
# ref_exa = "ROLL119-270 TISM1-QR-ALU-SAC-NUM-J3" # 7
# ref_exa = "ROLL149-270 TISM1-QR-RECHARGE-NUM-J1" # 6
# ref_exa = "ECOROLL84-PVC DOSGRIS-QR-ALUL-SAC-NUM-J2" # 7
# ref_exa = "ROLL EXT-300 TOIL NOIR-2ID-QRV-ALU-SAC-NUM-J3" # 8
# ref_exa = "ROLL EXT-300 TOIL NOIR-2DIF-QRV-ALU-SAC-NUM-J3" # 8
# ref_exa = "ROLL EVOL-270 TISM1-QR-ALURENF-SOUPNYL-NUM-J3" # 7
# ref_exa = "ROLLA4-PVC DOSGRIS-PMR-QR-ALU-NUM-J3" # 7
# ref_exa = "ROLL200x250-300 BIOTEX-QR-ALU-SAC-NUM-J4" # 7
# ref_exa = "ROLLUP-OUTDOOR-850X2020-300G-POLYESTER_BACKBLACK-2P-QBOTH-SAME_VISUAL-PRINTING_SUPPORT_SYSTEM"
# ref_exa = "ROLLUP-OUTDOOR-850X2020-300G-POLYESTER_BACKBLACK-2P-QBOTH-2DIFF_VISUAL-PRINTING_SUPPORT_SYSTEM"
# ref_exa = "ROLLUP-CARDBOARD-785X2000-280G-COTTON_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_ONLY"
# ref_exa = "ROLLUP-DOUBLE-840X2040-270G-POLYESTER_M1-2P-QBOTH-SAME_VISUAL-PRINTING_SUPPORT_ONLY"
# ref_exa = "ROLLUP-MINI-210X297-195U-PVC_GREYBACK-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_SYSTEM"
# ref_exa = "ROLLUP-DISCOUNT-840X2040-195U-PVC_BLACKBACK-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_SYSTEM"
# ref_exa = "ROLLUP-DISCOUNT-840X2040-270G-POLYESTER_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_SYSTEM"
# ref_exa = "ROLLUP-CLASSIC-840X2040-270G-POLYESTER_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_SYSTEM"
# ref_exa = "ROLLUP-OUTDOOR-850X2020-300G-POLYESTER_BACKBLACK-2P-QBOTH-SAME_VISUAL-PRINTING_SUPPORT_ONLY"
# ref_exa = "ROLLUP-PREMIUM-800X2100-260G-POLYESTER_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_SYSTEM"
# ref_exa = "ROLLUP-XXL-990X2040-270G-POLYESTER_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_ONLY"
# ref_exa = "ROLLUP-DISCOUNT-840X2040-375G-PVC_BLACKBACK_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_ONLY"
# ref_exa = "ROLLUP-CLASSIC-840X2040-450G-BAN_PVC_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_ONLY"
# ref_exa = "ROLLUP-DISCOUNT-840X2040-450G-BAN_PVC_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_ONLY"
# ref_exa = "ROLLUP-CLASSIC-840X2040-450G-PVC_BLACKBACK_M1-1P-QFRONT-ONE_VISUAL-PRINTING_SUPPORT_ONLY"

# url = Rollup(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")