from product import Product
import colored

color_white = colored.fg("white")
color_black = colored.fg("black")
color_red = colored.fg("light_red")
color_green = colored.fg("light_green")

# Fonction de traitement pour les produits de type "Flyer"
def Flyer(ref, origin):
    """
    Gère la configuration des flyers standards et des accroche-portes.
    Identifie le format, le type de papier (Classic, Recyclé, Synthétique)
    et les finitions (pelliculage, vernis 3D, dorure).
    """
    product = Product(ref, origin)
    len_normal = 5

    family = product.get_family()
    
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
    if product.get_origin_product() == "exa":
        product.get_list_selection_field_size(family)
        paper = product.get_ref_exa_paper()
        product.set_substrate(paper)
        product.set_selection_substrate()
        
        # Cas spécifique : Accroche-porte ou Découpe à la forme (FLYCUT)
        if "FLYCUT" in product.get_ref_exa():
            size = product.get_ref_exa_split()[-3]
            trad_size = product.get_trad_size(size)
            product.set_size(trad_size)
            product.set_selection_size()
            
            # Bascule vers la famille FLY-FORME
            product.set_url_family("FLY-FORME")
            product.set_objectID("FLY-FORME")
            product.set_selection_objectID()
        
        # Cas général : Flyer rectangulaire standard
        else:
            size = product.get_ref_exa_split()[0][3:]
            trad_size = product.get_trad_size(size)
            product.set_size(trad_size)
            product.set_selection_size()

            # Sélection automatique de la sous-famille selon le papier
            if paper in product.get_list_paper_family("CLASSIC") and product.get_url_family() == "":
                product.set_url_family(family + "-CLASSIC")
                product.set_objectID(family + "-CLASSIC")
                product.set_selection_objectID()

            elif paper in product.get_list_paper_family("RECYCLED") and product.get_url_family() == "":
                product.set_url_family(family + "-RECYCLED")
                product.set_objectID(family + "-RECYCLED")
                
            elif paper in product.get_list_paper_family("SYNTH") and product.get_url_family() == "":
                product.set_url_family(family + "-SYNTH")
                product.set_objectID(family + "-SYNTH")
                product.set_selection_objectID()

        # Analyse du niveau de finition selon la longueur de la référence
        
        # Niveau 1 : Pas de finition particulière
        if  product.get_len_ref_exa() == len_normal:
            product.set_color(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_color()
            product.set_lamination("None")
            product.set_selection_lamination()
            
        # Niveau 2 : Finition simple (pelliculage) ou option spécifique
        elif product.get_len_ref_exa() == len_normal + 1:
            if "FLYCUT" in product.get_ref_exa():
                pass # Déjà traité plus haut
                
            # Vérification de l'emplacement de la colorimétrie
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_color():
                product.set_color(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_color()
                
            # Extraction du pelliculage si présent
            elif product.get_ref_exa_split()[len_normal-2] in product.get_trad_list_color():
                product.set_color(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_color()
                product.set_lamination(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_lamination()

        # Niveau 3 : Finitions multiples ou options complexes
        elif product.get_len_ref_exa() == len_normal + 2:
            if "FLYCUT" in product.get_ref_exa():
                pass
                
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_color():
                return None # Cas non géré
                
            elif product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_lamination():
                product.set_color(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_color()
                product.set_lamination(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_lamination()

        # Niveau 4 : Finitions LUXE (Vernis 3D / Dorure)
        elif product.get_len_ref_exa() == len_normal + 3:
            product.set_url_family(family + "-LUXE")
            product.set_objectID(family + "-LUXE")
            product.set_selection_objectID()   
            product.set_color(product.get_ref_exa_split()[len_normal-2])
            product.set_selection_color()
            product.set_lamination(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_lamination()
            
            two_finishes = "-".join(product.get_ref_exa_split()[len_normal-1:len_normal+1])
            
            # Application des finitions spéciales Recto ou Recto/Verso
            if two_finishes in product.get_trad_list_special_finish_recto() or two_finishes in product.get_trad_list_special_finish_verso():
                if two_finishes in product.get_trad_list_special_finish_recto():
                    product.set_finish_special_recto(two_finishes)
                    product.set_selection_finish_special_recto()
                    product.set_finish_color(two_finishes)
                    product.set_selection_finish_color("&Foil+Color=")
                    product.set_finish_special_verso("None")
                    product.set_selection_finish_special_verso()
                else:
                    product.set_finish_special_recto(two_finishes)
                    product.set_selection_finish_special_recto()
                    product.set_finish_color(two_finishes)
                    product.set_selection_finish_color("&Foil+Color=")
                    product.set_finish_special_verso(two_finishes)
                    product.set_selection_finish_special_verso()
            else:
                return None, None 

    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
    if product.get_origin_product() == "ing":
        product.get_list_selection_field_size(family)
        paper = product.get_ref_exa_paper()
        product.set_substrate(paper)
        product.set_selection_substrate()
        color = product.get_ref_exa_split()[6]
        product.set_color(color)
        product.set_selection_color()
        
        # Cas spécifique : Accroche-porte ou formes rondes (DIAM140)
        if "DOOR_HANGER" in product.get_ref_exa() or "RETROCAR_HANGER" in product.get_ref_exa() or "DIAM140" in product.get_ref_exa():
            size = product.get_ref_exa_split()[1]
            trad_size = product.get_trad_size(size)
            product.set_selection_cut_shape(trad_size)
            product.set_url_family("FLY-FORME")
            product.set_objectID("FLY-FORME")
            product.set_selection_objectID()
        
        # Cas général : Formats rectangulaires standards
        else:
            size = product.get_ref_exa_split()[1]
            trad_size = product.get_trad_size(size)
            product.set_size(trad_size)
            product.set_selection_size()

            # Classification par papier (ING)
            if paper in product.get_list_paper_family("CLASSIC") and product.get_url_family() == "":
                product.set_url_family(family + "-CLASSIC")
                product.set_objectID(family + "-CLASSIC")
                product.set_selection_objectID()

            elif paper in product.get_list_paper_family("RECYCLED") and product.get_url_family() == "":
                product.set_url_family(family + "-RECYCLED")
                product.set_objectID(family + "-RECYCLED")
                
            elif paper in product.get_list_paper_family("SYNTH") and product.get_url_family() == "":
                product.set_url_family(family + "-SYNTH")
                product.set_objectID(family + "-SYNTH")
                product.set_selection_objectID()

        # Analyse du niveau de finition ING
        
        # Niveau 1 : Pelliculage standard
        if "NOFINISH2" in product.get_ref_exa() and "NOFINISH3" in product.get_ref_exa():
                lamination = "-".join(product.get_ref_exa_split()[8:11])
                product.set_lamination(lamination)
                product.set_selection_lamination()
            
        # Niveau 2 : Une finition Luxe (Vernis/Dorure) + Pelliculage
        elif not "NOFINISH2" in product.get_ref_exa() and "NOFINISH3" in product.get_ref_exa():
            product.set_url_family(family + "-LUXE")
            product.set_objectID(family + "-LUXE")
            lamination = "-".join(product.get_ref_exa_split()[11:14])
            product.set_lamination(lamination)
            product.set_selection_lamination()
            
            two_finishes = "-".join(product.get_ref_exa_split()[8:11])

            # Détermination Recto ou Recto/Verso pour la finition Luxe
            if product.get_ref_exa_split()[9:12] in product.get_trad_list_special_finish_front_side():
                product.set_finish_special_recto(two_finishes)
                product.set_selection_finish_special_recto()
                product.set_finish_color(two_finishes)
                product.set_selection_finish_color("&Foil+Color=")
                product.set_finish_special_verso("None")
                product.set_selection_finish_special_verso()
            else:
                product.set_finish_special_recto(two_finishes)
                product.set_selection_finish_special_recto()
                product.set_finish_color(two_finishes)
                product.set_selection_finish_color("&Foil+Color=")
                product.set_finish_special_verso(two_finishes)
                product.set_selection_finish_special_verso()


        # Niveau 3 : Finitions Luxe multiples (ex: Vernis 3D + Dorure)
        elif not "NOFINISH3" in product.get_ref_exa():
            product.set_url_family(family + "-LUXE")
            product.set_objectID(family + "-LUXE")
            lamination  = "-".join(product.get_ref_exa_split()[14:16])
            product.set_lamination(lamination)
            product.set_selection_lamination()
            
            two_finishes = "-".join(product.get_ref_exa_split()[8:14])

            if two_finishes in product.get_trad_list_special_finish_front_side():
                product.set_finish_special_recto(two_finishes)
                product.set_selection_finish_special_recto()
                product.set_finish_color(two_finishes)
                product.set_selection_finish_color("&Foil+Color=")
                product.set_finish_special_verso("None")
                product.set_selection_finish_special_verso()
            else:
                product.set_finish_special_recto(two_finishes)
                product.set_selection_finish_special_recto()
                product.set_finish_color(two_finishes)
                product.set_selection_finish_color("&Foil+Color=")
                product.set_finish_special_verso(two_finishes)
                product.set_selection_finish_special_verso()
        
    # --- CONTRÔLES DE SÉCURITÉ ET ERREURS ---
    
    # Exclusion des prédécoupes (1LINE, 2LINE...) non gérées par cet objet
    if "1LINE" in product.get_ref_exa() or "2LINE" in product.get_ref_exa() or "3LINE" in product.get_ref_exa() or "4LINE" in product.get_ref_exa():
        product.add_error_log(f"{color_red}Flyer avec prédécoupe non prise en charge{color_black}")
        return None, None, product.get_error_log()
        
    # Exclusion des coins ronds (doit être traité par Card ou objet spécifique)
    elif "ROUND" in product.get_ref_exa():
        product.add_error_log(f"{color_red}Flyer avec coins ronds non prise en charge{color_black}")
        return None, None, product.get_error_log()
        
    # Validation finale des champs pour les accroche-portes
    elif "FLYCUT" in product.get_ref_exa() or "DOOR_HANGER" in product.get_ref_exa() or "RETROCAR_HANGER" in product.get_ref_exa() or "DIAM140" in product.get_ref_exa():
        if product.get_selection_cut_shape() == ""\
            or product.get_selection_substrate() == ""\
            or product.get_selection_color() == ""\
            or product.get_selection_lamination() == "":
            return None, None, product.get_error_log()
            
    # Validation finale pour les flyers standards
    else:
        if product.get_selection_size() == ""\
            or product.get_selection_substrate() == ""\
            or product.get_selection_color() == ""\
            or product.get_selection_lamination() == "":
            return None, None, product.get_error_log()
    

    # --- CONSTRUCTION DE L'URL FINALE ---
    product.set_url_product(
        product.get_url_exa() + product.get_url_family() + "?"
        + product.get_selection_objectID()
        + "#selection:" 
        + product.get_selection_size()
        + product.get_selection_cut_shape()
        + product.get_selection_substrate()
        + product.get_selection_color()
        + product.get_selection_lamination()
        + product.get_selection_finish_special_recto()
        + product.get_selection_finish_color()
        + product.get_selection_finish_special_verso()
        + "&Certificate=Sans"
        )

    return product.get_url_product(), product.get_url_family()

# ref_exa = "FLYA5-350 DM-PSTRV-QRV-UV3DR-ARG CHAUD-OFF-J4"
# ref_exa = "FLYA5-350 DM-PSTRV-QRV-OFF-J4"
# ref_exa = "FLYA5-230 INDECH-QR-OFF-J4"
# ref_exa = "FLYA5-450 INDECH-PMRV-QRV-OFF-J4"
# ref_exa = "FLYCUT-300 CB-PBR-QRV-PORTE GM-OFF-J4"
# ref_exa= "FLYA5-135 CB-QRV-OFF-J4"
# ref_exa = "FLYA4-300 CB-QRV-OFF-J8"
# ref_exa = "FLY-210X297-135G-GLOSS-PORT-2P-QBOTH-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE"
# ref_exa = "FLY-DIAM140-300G-GLOSS-NOOR-2P-QBOTH-NOCORNER-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE"
# ref_exa = "DOOR_HANGER-100X250-300G-GLOSS-PORT-2P-QBOTH-NOCORNER-COATED-GLOSS-BOTH-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE"
# ref_exa = "RETROCAR_HANGER-150X210-300G-GLOSS-PORT-2P-QBOTH-NOCORNER-COATED-GLOSS-BOTH-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE"
# ref_exa = "FLY-99X210-90G-OFF-PORT-1P-QFRONT-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-1LINE"
# ref_exa = "FLY-210X297-300G-GLOSS-PORT-2P-QBOTH-SQUARE-COATED-GLOSS-FRONT-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE"
# ref_exa = "FLY-210X297-350G-MAT-PORT-1P-QFRONT-SQUARE-3D_SELECT-GLOSS-FRONT-HOT_GILDING-GOLD-FRONT-SOFTTOUCHCOAT-FRONT-0LINE"

# url = Flyer(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")