from product import Product

# Fonction de traitement pour les produits de type "Panneau" (Supports rigides)
def Panneau(ref, origin, quantite):
    """
    Gère la configuration des panneaux rigides (Akilux, Dibond, PVC, Plexi, etc.).
    Cette fonction traite les formats standards et sur mesure, ainsi que les options
    de finition spécifiques aux supports rigides (œillets, rainage, perforations).
    """
    product = Product(ref, origin)
    
    # Classification des familles de supports pour adapter les options disponibles
    soft_family = ["AKILUX", "AKYLUX","AKIPRINT", "PP_HONEYCOMB_PANEL"] # Supports alvéolaires
    solid_family = ["DIB", "ALUDIBOND", "PVC_FOAM_RIGID_PANEL_B1", "PVC_FOAM_RIGID_PANEL", "FOREX"] # Supports denses
    publi_family = ["EXPAND_PVC", "WHITE_CARDBOARD", "OUT", "PVC"] # Publicitaire (souvent sur mesure)
    indoor_family = ["KAPA_PLAST", "KAPA_LINE", "KAPA_TEX", "VISCOM", "PLEXI"] # Intérieur / Déco
    outdoor_family = ["AKILUX", "PP_HONEYCOMB_PANEL", "AKIPRINT", "DIB", "PVC_FOAM_RIGID_PANEL_B1", "PVC_FOAM_RIGID_PANEL", "FOREX", "KIBOX"]
    with_perfo_family = ["KIBOX"] # Supports acceptant les perforations spécifiques
    construction_family = ["AKILUX", "AKIPRINT", "PP_HONEYCOMB_PANEL", "DIB", "KIBOX"]
    
    # Liste des codes de perforation autorisés
    perfo_list = ["10PERFO", "12PERFO", "2PERFO", "4PERFO", "6PERFO", "8PERFO", "1PERFO", "4PERFO10MM_CORNERS30EDGE", "4PERFO5MM_CORNERS15EDGE", "4PERFO8MM_CORNERS30EDGE", "PERFO_2_HEAD", "4PERFO_CORNERS", "UP_LEFT_HOLE", "UP_CENTER_HOLE", "UP_RIGHT_HOLE", "PERFO_2_LEFT", "PERFO_4_LEFT", "PERFO_2_RIGHT", "PERFO_4_RIGHT", "PERFO", "OBLONG_14X3", "ROUND_DIAM4.5", "4PERFO4MM_CORNERS20EDGE", "4PERFO6MM_CORNERS20EDGE", "PERFO_OPPOSITE", "PERFO_HEAD", "PERFO2_HEAD_LINK", "PERFO_HEAD_EYELET", "1PERFO4MM", "6PERFO_3LEFT_3RIGHT", "6PERFO_3UP_3DOWN", "8PERFO_4CORNERS_1MID_EACHSIDE", "PERFO_BINDING_SIDE", "2PERFO5MM_HEADCORNERS15EDGE", "4PERFO6MM_CORNERS30EDGE", "4PERFO3MM_CORNERS35EDGE", "1PERFO6MM", "2PERFO5MM_CORNERS15EDGE", "2PERFO_HEAD"]
    
    len_normal = 13
    largeur = ""
    hauteur = ""

    quantity = str(quantite)
    # quantite = input("Quelle quantité pour ce produit ? ") 
    # quantite = "5"
    colo = ""
    decoupe = ""
    oeillet  = ""
    pelliculage = ""
    family = product.get_family()
    product.get_list_selection_field_size(family)
    if product.get_ref_exa().startswith("PAN") or product.get_ref_exa().startswith("PVC"):
        # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
        if product.get_origin_product() == "ing":
            grammage = product.get_ref_exa_split()[3]
            support = product.get_ref_exa_split()[4]
            perfo = product.get_ref_exa_split()[10]
            product.set_support(grammage + "-" + support)
            product.set_selection_support()
            
            # Gestion des perforations (œillets ou trous)
            if support in with_perfo_family and perfo in ["4PERFO_CORNERS", "2PERFO_HEAD", "NOPERFO"]:
                product.set_selection_perforation("&Perforation+M1=", perfo)
            elif perfo in perfo_list:
                return None, None # Refus si perfo non gérée
                
            # Dispatching vers les sous-familles Exaprint (SOFT, SOLID, PUBLI, etc.)
            if support in soft_family:
                product.set_url_family(family + "-SOFT")
                product.set_objectID(family + "-SOFT")
            elif support in solid_family:
                product.set_url_family(family + "-SOLID")
                product.set_objectID(family + "-SOLID")
            elif support in publi_family:
                product.set_url_family(family + "-PUBLI")
                product.set_objectID(family + "-PUBLI")
            elif support in indoor_family:
                product.set_url_family(family + "-INDOOR")
                product.set_objectID(family + "-INDOOR")
            elif support in outdoor_family:
                product.set_url_family(family + "-OUTDOOR")
                product.set_objectID(family + "-OUTDOOR")
            product.set_selection_objectID()

            size = product.get_ref_exa_split()[2]
            # Détermination du format fermé ou sur mesure
            if support == "KIBOX" or support == "EXPAND_PVC":
                trad_size = product.get_trad_size_panel("", size)
            else:
                trad_size = product.get_trad_size_panel(size, size)
            
            colo = product.get_ref_exa_split()[5]
            decoupe = product.get_ref_exa_split()[6]
            
            # Gestion spécifique du rainage pour l'Akilux 3.5mm
            if grammage == "3.5MM" and family == "AKILUX" and colo == "QR":
                rainage = product.get_ref_exa_split()[10]
                product.set_rainage(rainage)
                product.set_selection_rainage() 

            # Extraction des options selon le type de support
            if support in soft_family:
                oeillet = product.get_ref_exa_split()[8]
                pelliculage = product.get_ref_exa_split()[7]
            elif "PLEXI" == support:
                oeillet = product.get_ref_exa_split()[10]
                pelliculage = product.get_ref_exa_split()[9]
            else:
                oeillet = product.get_ref_exa_split()[9]
                pelliculage = product.get_ref_exa_split()[8]
            
            if support in solid_family:
                product.set_panel_color("Blanc")
                product.set_selection_panel_color()

        # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
        elif product.get_origin_product() == "exa":
            grammage = product.get_ref_exa_split()[1].split(" ")[0]
            support = product.get_ref_exa_split()[1].split(" ")[1]
            product.set_support(grammage + " " + support)
            product.set_selection_support()
            if support in soft_family:
                product.set_url_family(family + "-SOFT")
                product.set_objectID(family + "-SOFT")
            elif support in solid_family:
                product.set_url_family(family + "-SOLID")
                product.set_objectID(family + "-SOLID")
            elif support in publi_family:
                # Uniquement en sur mesure
                product.set_url_family(family + "-PUBLI")
                product.set_objectID(family + "-PUBLI")

            elif support in indoor_family:
                product.set_url_family(family + "-INDOOR")
                product.set_objectID(family + "-INDOOR")
            elif support in outdoor_family:
                product.set_url_family(family + "-OUTDOOR")
                product.set_objectID(family + "-OUTDOOR")
            product.set_selection_objectID()

            # product.set_size("Sur mesure") # Sur mesure sous entendu, pas de champs
            size = product.get_ref_exa_split()[0].replace("PAN", "").replace("PLAQ", "").replace("PLAQAL", "").replace("PLAQAC", "").replace("PLAQPLEX", "").replace("PVC","").replace("ALUD","").replace("AKI","")
            # cas particulier si format pas reconnu
            # champs &Format+M1=Sur+mesure
            # champs &Largeur+M1=20&Hauteur+M1=20
            support_of_pvc = grammage
            if support_of_pvc == "PVC": # PVC expansé
                product.set_url_family(family + "-PUBLI")
                product.set_objectID(family + "-PUBLI")
                product.set_selection_objectID()
                list_size_convert = {"A3":"29.7x42","A2":"42x59.4", "A1":"60x80", "A0":"80x120"}
                size = list_size_convert[size]
                trad_size = product.get_trad_size_panel("", size)
            else:
                trad_size = product.get_trad_size_panel(size, size)

            if product.get_ref_exa_first_element().startswith("PLAQALUDIB"):
                # Des finitions euvent être présentes
                colo = product.get_ref_exa_split()[3]
            else:
                colo = product.get_ref_exa_split()[2]
            #decoupe = product.get_ref_exa_split()[6]
            # Disponible qu'en recto seul et Polypropylène alvéolaire 3,5 mm seulement
            if grammage == "3.5MM" and family == "AKILUX" and (colo == "QR" or colo == "QFRONT"):
                rainage = "Sans"
                product.set_rainage(rainage)
                product.set_selection_rainage() 

            if "OEIL" in product.get_ref_exa():
                oeillet = product.get_ref_exa_split()[4]
            if "PBR" in product.get_ref_exa() or "PSR" in product.get_ref_exa():
                pelliculage = product.get_ref_exa_split()[2]
            if "PLEXI" == support:
                if "4PERF" in product.get_ref_exa():
                    perfo = product.get_ref_exa_split()[4]
                if "FD" in product.get_ref_exa():
                    fond = product.get_ref_exa_split()[2]

            decoupe = "" #Normal

    elif product.get_ref_exa().startswith("BUILDING_BOARD"):
        if product.get_origin_product() == "ing":
            print_zone = product.get_ref_exa_split()[10]
            if print_zone != "TURN_EDGE":
                # Exa ne propose pas de perfo
                return None, None
            grammage = product.get_ref_exa_split()[2]
            support = product.get_ref_exa_split()[3]
            perfo = product.get_ref_exa_split()[8]
            product.set_support(grammage + "-" + support)
            if support not in soft_family and "PERFO" in perfo:
                if perfo != "NOPERFO":
                    # Exa ne propose pas de perfo
                    return None, None
        
            product.set_url_family(family)
            product.set_objectID(family)
            product.set_selection_objectID()
            size = product.get_ref_exa_split()[1]
                # cas particulier si format pas reconnu
                # champs &Format+M1=Sur+mesure
                # champs &Largeur+M1=20&Hauteur+M1=20
            trad_size = product.get_trad_size_panel(size, size)
            colo = product.get_ref_exa_split()[4]
            decoupe = product.get_ref_exa_split()[5]
            oeillet = product.get_ref_exa_split()[7]
            pelliculage = product.get_ref_exa_split()[6]

    elif product.get_ref_exa().startswith("PLAQALUDI") or product.get_ref_exa().startswith("PLAQAKI"): 
        support = product.get_ref_exa_split()[1].split(" ")[0]
        grammage = (product.get_ref_exa_split()[1].split(" ")[1] if len(product.get_ref_exa_split()[1].split(" ")) > 1 else product.get_ref_exa_split()[1])
        (product.set_support(support + " " + grammage) if len(product.get_ref_exa_split()[1].split(" ")) > 1 else product.set_support(grammage))
        product.set_selection_support()
        product.set_url_family(family + "-" + support)
        product.set_objectID(family + "-" + support)
        product.set_selection_objectID()

        # product.set_size("Sur mesure") # Sur mesure sous entendu, pas de champs
        size = product.get_ref_exa_split()[0].replace("PLAQALUDIB","").replace("PLAQAKI","")
        # champs &Format+M1=Sur+mesure
        # champs &Largeur+M1=20&Hauteur+M1=20
        support_of_pvc = grammage
        trad_size = product.get_trad_size_panel(size, size)

        # Des finitions euvent être présentes
        if product.get_ref_exa_split()[2] not in product.get_trad_list_color():
            colo = product.get_ref_exa_split()[3]
        else:
            colo = product.get_ref_exa_split()[2]

        #decoupe = product.get_ref_exa_split()[6]
        # Disponible qu'en recto seul et Polypropylène alvéolaire 3,5 mm seulement
        if grammage == "3.5MM" and family == "AKILUX" and (colo == "QR" or colo == "QFRONT"):
            rainage = "Sans"
            product.set_rainage(rainage)
            product.set_selection_rainage() 

        if "OEIL" in product.get_ref_exa():
            oeillet = product.get_ref_exa_split()[4]
        if "PBR" in product.get_ref_exa() or "PSR" in product.get_ref_exa():
            pelliculage = product.get_ref_exa_split()[2]
        if "PSR" in product.get_ref_exa() or "PSR" in product.get_ref_exa():
            pelliculage = product.get_ref_exa_split()[2]

        decoupe = "" #Normal
    
    elif product.get_ref_exa().startswith("PLAQ"):
        if product.get_origin_product() == "exa":
            support = product.get_ref_exa_split()[1].split(" ")[0]
            grammage = (product.get_ref_exa_split()[1].split(" ")[1] if len(product.get_ref_exa_split()[1].split(" ")) > 1 else product.get_ref_exa_split()[1])
            product.set_support(support + " " + grammage) if len(product.get_ref_exa_split()[1].split(" ")) > 1 else product.set_support(grammage)
            product.set_selection_support()
            product.set_url_family(family + "-" + support)
            product.set_objectID(family + "-" + support)
            product.set_selection_objectID()
            temp_ref_exa = product.get_ref_exa().replace("-NUM", "").replace("-RUSH", "").replace("-J3", "").replace("-J4", "").replace("-J6", "").replace("-J8", "").replace("-J10", "")
            product.set_selection_fp_page(product.get_list_fp_page(temp_ref_exa, 0))

            if product.get_url_family() == ""\
                or product.get_selection_fp_page() is None:
                return None, None, product.get_error_log()  
            product.set_url_product(
                product.get_url_exa() + product.get_url_family() + "?"
                + product.get_selection_objectID()
                + "#" 
                + product.get_selection_fp_page()
                )

            return product.get_url_product(), None

    # --- FINALISATION DES SÉLECTIONS ET CONSTRUCTION DE L'URL ---
    
    # Gestion des dimensions sur mesure (tuple retourné par trad_size)
    if type(trad_size) is tuple:
        largeur, hauteur = trad_size
        product.set_size("Sur mesure")
        product.set_selection_size()
    else:
        product.set_size(trad_size)
        product.set_selection_size()
    
    product.set_selection_objectID()
    product.set_selection_support()
    product.set_impression(colo)
    product.set_selection_impression()
    product.set_decoupe(decoupe)
    product.set_selection_decoupe()
    product.set_oeillet(oeillet)
    product.set_selection_oeillet()
    product.set_pelliculage(pelliculage)
    product.set_selection_pelliculage()
    product.set_quantite(quantity)
    product.set_selection_quantite()

    # Validation des champs obligatoires
    if product.get_selection_support() == ""\
        or product.get_selection_impression() == ""\
        or product.get_selection_pelliculage() == ""\
        or product.get_selection_decoupe() == "":
        return None, None, product.get_error_log()
    
    # Assemblage de l'URL avec injection des dimensions personnalisées si nécessaire
    product.set_url_product(
        product.get_url_exa() 
        + product.get_url_family() 
        + "?"
        + product.get_selection_objectID()
        + "#selection:"
        + (product.get_selection_size() if "EXPAND_PVC" not in product.get_ref_exa() or "KIBOX" not in product.get_ref_exa() else "") 
        + ("&Largeur+M1=" + largeur if largeur != "" else "")
        + ("&Hauteur+M1=" + hauteur if hauteur != "" else "")
        + product.get_selection_support()
        + (product.get_selection_panel_color() if support in solid_family else "")
        + product.get_selection_impression()
        + product.get_selection_pelliculage()
        + product.get_selection_decoupe()
        + (product.get_selection_rainage() if (grammage == "3.5MM" and family == "AKILUX" and colo == "QR") else "")
        + (product.get_selection_oeillet() if support in soft_family else "")
        + (product.get_selection_perforation() if product.get_selection_perforation() != "" else "")
        + product.get_selection_quantite()
        )
    return product.get_url_product(), None

# ref_ing = "PANELECO-NOCATEGORY-600X800-3.5MM-AKILUX-QBOTH-STRAIGHT-NOFINISH-4EYES_CORNERS-NOPERFO-0CREASE_PANEL-NOFIXING-STD" # 13
# ref_ing = "PANELECO-NOCATEGORY-800X1200-3.5MM-AKILUX-QBOTH-STRAIGHT-NOFINISH-4EYES_CORNERS-NOPERFO-0CREASE_PANEL-NOFIXING-STD" # 13
# ref_ing = "PANELECO-NOCATEGORY-400X600-3.5MM-AKILUX-QBOTH-STRAIGHT-NOFINISH-NOEYE-NOPERFO-0CREASE_PANEL-NOFIXING-STD" # 13
# ref_ing = "PANEL-NOCATEGORY-400X600-4MM-AKILUX-QBOTH-STRAIGHT-NOFINISH-NOEYE-NOPERFO-0CREASE_PANEL-NOFIXING-STD" # 13
# ref_ing = "PANEL-NOCATEGORY-400X600-3MM-AKIPRINT-QBOTH-STRAIGHT-NOFINISH-NOEYE-NOPERFO-1CREASE_PANEL-NOFIXING-STD" # 13
# ref_ing = "PANEL-NOCATEGORY-400X600-3MM-AKIPRINT-QBOTH-STRAIGHT-NOFINISH-4EYES_CORNERS-NOPERFO-1CREASE_PANEL-NOFIXING-STD" # 13
# ref_ing = "PANEL-NOCATEGORY-400X600-3MM-DIB-QBOTH-CUSTOM-NOSUPPORT-GLOSS_ANTIUV_ANTITAG_SUPERGLUE-NOEYE-NOPERFO-NOFIXING-STD" # 13
# ref_ing = "PANEL-NOCATEGORY-800X800-3MM-DIB-QBOTH-ROUND-NOSUPPORT-GLOSS_ANTIUV_ANTITAG_SUPERGLUE-NOEYE-NOPERFO-NOFIXING-STD" # 13
# ref_ing = "PANEL-NOCATEGORY-420X1188-5MM-PVC_FOAM_RIGID_PANEL_B1-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-STD"
# ref_ing = "PANEL-NOCATEGORY-400X600-555G-WHITE_CARDBOARD-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-STD"
# ref_ing = "PANEL-NOCATEGORY-400X600-3MM-EXPAND_PVC-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-STD"
# ref_ing = "PANEL-NOCATEGORY-400X600-5MM-VISCOM-QBOTH-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-PICTURE"
# ref_ing = "PANEL-NOCATEGORY-400X600-10MM-KAPA_LINE-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-PICTURE"
# ref_ing = "PANEL-NOCATEGORY-400X600-5MM-KAPA_PLAST-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-PICTURE"
# ref_ing = "PANEL-NOCATEGORY-400X600-5MM-KAPA_TEX-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-PICTURE"
# ref_ing = "PANEL-NOCATEGORY-400X600-3MM-PLEXI-QFRONT-STRAIGHT-NOSUPPORT-WINDOWPANE_INCL-NOFINISH-NOEYE-NOPERFO-NOFIXING-PICTURE_INC"
# ref_ing = "BUILDING_BOARD-800X1200-3.5MM-AKILUX-QBOTH-STRAIGHT-NOFINISH-NOEYE-NOPERFO-NOFIXING-EDGE_EDGE" # Impossible à faire
# ref_ing = "BUILDING_BOARD-800X1200-3MM-AKILUX-QFRONT-STRAIGHT-NOFINISH-NOEYE-NOPERFO-NOFIXING-TURN_EDGE"
# ref_ing = "PANEL-NOCATEGORY-400X600-10MM-KIBOX-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-4PERFO_CORNERS-NOFIXING-PICTURE"
# ref_ing = "PANEL-NOCATEGORY-400X600-10MM-KIBOX-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-2PERFO_HEAD-NOFIXING-PICTURE"
# ref_ing = "PAN40x60-555 OUT-QR-NUM-J4"
# ref_ing = "PAN30x40-555 OUT-QR-NUM-J4"
# ref_ing = "PAN30x40-555 OUT-QR-NUM-J4"
# ref_ing = "PAN35x45-555 OUT-QR-NUM-J4"
# ref_ing = "PAN50x70-555 OUT-QR-NUM-J4"
# ref_ing = "PAN60x80-555 OUT-QR-NUM-J4"
# ref_ing = "PAN70x100-555 OUT-QR-NUM-J4"
# ref_ing = "PVCA3-PVC 3-QR-NUM-J3"
# ref_ing = "PVCA3-PVC 5-QR-NUM-J3"
# ref_ing = "PVCA3-PVC 10-QR-NUM-J3"
# ref_ing = "PVCA2-PVC 3-QR-NUM-J3"
# ref_ing = "PVCA2-PVC 5-QR-NUM-J3"
# ref_ing = "PVCA2-PVC 10-QR-NUM-J3"
# ref_ing = "PVCA1-PVC 3-QR-NUM-J3"
# ref_ing = "PVCA1-PVC 5-QR-NUM-J3"
# ref_ing = "PVCA1-PVC 10-QR-NUM-J3"
# ref_ing = "PVC100x50-PVC 5-QR-NUM-J3"
# ref_ing = "PVC100x50-PVC 10-QR-NUM-J3"
# ref_ing = "PVC80x80-PVC 5-QR-NUM-J3"
# ref_ing = "PVC80x80-PVC 10-QR-NUM-J3"
# ref_ing = "PVCA0-PVC 10-QR-NUM-J3"
# ref_ing = "PLAQ10X5-ACRY-FDALU-GN R-4PERF-GRAVL-J4"
# ref_ing = "PLAQ10X5-ACRY-FDGRISF-GB R-BRAILLE-4PERF-GRAVL-J8"
# ref_ing = "PLAQ10X5-LAITON-FDLAITON-GB R-GRAVM-J10"
# ref_ing = "PLAQ10X5-ALU-FDORM-GB R-4PERF-GRAVM"
# ref_ing = "PLAQPLEX20x30-PLEXY T-NUM-J3"
# ref_ing = "PLAQAC29,7x21-VERRE-QR-BLANC-NUM-J4"
# ref_ing = "PLAQAKI40x60-AKYLUX 3,5-QR-NUM-J3"
# ref_ing = "PLAQAKI40x60-AKYLUX 3,5-QR-NUM-OEIL-J3"
# ref_ing = "PLAQALUDIB20x30-ALUDIBOND-QR-NUM-J3"
# ref_ing = "PLAQALUDIB40x60-ALUDIBOND-PBR-QR-NUM-J3"


# ref_ing = "PANEL-NOCATEGORY-400X600-555G-WHITE_CARDBOARD-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-STD"
# sort en sur mesure alors que dispo
# url = Panneau(ref_ing, "exa", 1)[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")