from product import Product

# Fonction de traitement pour les produits de type "Tête de lettre"
def TeteLettre(ref, origin):
    """
    Gère la configuration des têtes de lettre.
    Analyse le grammage, le papier (Standard, Recyclé, Luxe)
    et les options de prédécoupe.
    """
    product = Product(ref, origin)
    
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
    if product.get_origin_product() == "exa":
        len_normal = 5
        family = product.get_family()
        product.get_list_selection_field_size(family)
    
        # Extraction du support et de la colorimétrie
        product.set_substrate(product.get_ref_exa_split()[1])
        product.set_selection_substrate()
        product.set_color(product.get_ref_exa_split()[2])
        product.set_selection_color()
        
        # Le format est généralement déduit de la famille (A4)
        size = family
        trad_size = product.get_trad_size(size)
        product.set_size(trad_size)
        product.set_selection_size()
        

        if "1PRED" in product.get_ref_exa() and "80 OFF RECY BLC" in product.get_ref_exa():
            product.set_url_family(family + "-RECYCLED-PRED")
            product.set_objectID(family + "-RECYCLED-PRED")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-RECYCLED-PRED"))
        if "1PRED" in product.get_ref_exa():
            product.set_url_family(family + "-PRED")
            product.set_objectID(family + "-PRED")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-PRED"))
        elif "80 OFF RECY BLC" in product.get_ref_exa():
            product.set_url_family(family + "-RECYCLED")
            product.set_objectID(family + "-RECYCLED")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-RECYCLED"))
        elif product.get_ref_exa_split()[-1] == "J5":
            product.set_url_family(family + "-ECONOMIQUE")
            product.set_objectID(family + "-ECONOMIQUE")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-ECONOMIQUE"))
        elif product.get_ref_exa_split()[-1] == "100 KING":
            product.set_url_family(family + "-LUXE")
            product.set_objectID(family + "-LUXE")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-LUXE"))
        elif product.get_ref_exa_split()[-1] == "J2":
            product.set_url_family(family + "-STANDARD")
            product.set_objectID(family + "-STANDARD")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-STANDARD"))
        elif product.get_ref_exa_split()[-1] == "RUSH":
            product.set_url_family(family +  "-EXARUSH")
            product.set_objectID(family + "-EXARUSH")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-EXARUSH"))
        product.set_selection_objectID()
        
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
    elif product.get_origin_product() == "ing":
        len_normal = 5
        family = product.get_family()
        product.get_list_selection_field_size(family)
        paper = "-".join(product.get_ref_exa_split()[2:4])
        product.set_substrate(paper)
        product.set_selection_substrate()
        product.set_color(product.get_ref_exa_split()[6])
        product.set_selection_color()
        
        size = product.get_ref_exa_split()[1]
        trad_size = product.get_trad_size(size)
        product.set_size(trad_size)
        product.set_selection_size() #Récupère la dimension
        

        if "1LINE" in product.get_ref_exa() and "RECYCLED" in product.get_ref_exa():
            product.set_url_family(family + "-RECYCLED-PRED")
            product.set_objectID(family + "-RECYCLED-PRED")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-RECYCLED-PRED"))
        elif "1LINE" in product.get_ref_exa():
            product.set_url_family(family + "-PRED")
            product.set_objectID(family + "-PRED")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-PRED"))
        elif "RECYCLED" in product.get_ref_exa():
            product.set_url_family(family + "-RECYCLED")
            product.set_objectID(family + "-RECYCLED")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-RECYCLED"))
        elif "100G-KINGDOM_WHITE" in product.get_ref_exa():
            product.set_url_family(family + "-LUXE")
            product.set_objectID(family + "-LUXE")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-LUXE"))
        else:
            product.set_url_family(family + "-ECONOMIQUE")
            product.set_objectID(family + "-ECONOMIQUE")
            product.set_selection_fp_page(product.get_list_fp_page(family + "-ECONOMIQUE"))
        
        
        product.set_selection_objectID()
        
        
    
    # Validation technique
    if product.get_url_family() == ""\
        or product.get_selection_fp_page() is None:
        return None, None, product.get_error_log()
    
    # Construction de l'URL finale
    product.set_url_product(
        product.get_url_exa() + product.get_url_family() + "?"
        + product.get_selection_objectID()
        + "#" 
        + product.get_selection_fp_page()
        )

    return product.get_url_product(), None

# ref_exa = "TDL-90 OFLA-QRV-OFF-J5"
# ref_exa = "TDL-90 OFLA-QR-1PRED-OFF-J5"
# ref_exa = "TDL-90 OFLA-QR-OFF-J5"
# ref_exa = "TDL-90 OFLA-QR-1PRED-OFF-J5"
# ref_exa = "TDL-90 OFLA-QR-OFF-J2"
# ref_exa = "TDL-90 OFLA-QR-NUM-RUSH"
# ref_exa = "TDL-80 OFF RECY BLC-QR-NV-OFF-J2"
# ref_exa = "LETTERHEAD-210X297-90G-OFF-PORT-1P-QFRONT-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOPERFO-0LINE"
# ref_exa = "LETTERHEAD-210X297-90G-OFF-PORT-1P-QFRONT-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOPERFO-1LINE"
# ref_exa = "LETTERHEAD-210X297-80G-RECYCLED-PORT-1P-QFRONT-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOPERFO-0LINE"
# ref_exa = "LETTERHEAD-210X297-80G-RECYCLED-PORT-1P-QFRONT-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOPERFO-1LINE"
# ref_exa = "LETTERHEAD-210X297-100G-KINGDOM_WHITE-PORT-1P-QFRONT-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOPERFO-0LINE"
# url = TeteLettre(ref_exa, "exa")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")