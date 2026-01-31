from product import Product

# Fonction de traitement pour les produits de type "Card" (Cartes de visite, correspondance, postales)
def Card(ref, origin):
    """
    Gère la logique complexe des cartes. 
    Analyse les formats, les types de papier (Classic, Recyclé, Synthétique) 
    ainsi que les nombreuses finitions (Luxe, Coins arrondis, Pelliculage).
    """
    product = Product(ref, origin)
    
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
    if product.get_origin_product() == "exa":
        len_normal = 5
        family = product.get_family()
        size = family
        trad_size = product.get_trad_size(size)
        product.set_size(trad_size)
        product.set_selection_orientation("Landscape") # Orientation par défaut
        product.set_substrate(product.get_ref_exa_paper())
        product.set_selection_substrate()
        
        # Détermination de la sous-famille selon le type de papier
        if product.get_ref_exa_paper() in product.get_list_paper_family("CLASSIC") and product.get_url_family() == "":
            product.get_list_selection_field_size(family +"-CLASSIC")
            product.set_selection_size() #Récupère la dimension
            product.set_url_family(family +"-CLASSIC")
            product.set_objectID(family +"-CLASSIC")
            product.set_selection_objectID()
        elif product.get_ref_exa_paper() in product.get_list_paper_family("RECYCLED") and product.get_url_family() == "":
            product.get_list_selection_field_size(family +"-RECYCLED")
            product.set_selection_size() #Récupère la dimension
            product.set_url_family(family +"-RECYCLED")
            product.set_objectID(family +"-RECYCLED")
            product.set_selection_objectID()
        elif product.get_ref_exa_paper() in product.get_list_paper_family("SYNTH") and product.get_url_family() == "":
            product.get_list_selection_field_size(family +"-SYNTH")
            product.set_selection_size() #Récupère la dimension
            product.set_url_family(family +"-SYNTH")
            product.set_objectID(family +"-SYNTH")
            product.set_selection_objectID()

        # CAS 1 : Référence courte - sans finition particulière ni coins arrondis
        if product.get_len_ref_exa() == len_normal: # pas de finition et pas de coins ronds, pas de perfo
            product.set_color(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_color()
            product.set_lamination("None")
            product.set_selection_lamination()
            # if "CPOS" in product.ref_exa: 
            #     product.set_selection_perforation(perforation="None")
            #     product.set_selection_cut_shape("None")

        # CAS 2 : Référence avec une option (Finition OU coins arrondis OU perforation)
        elif product.get_len_ref_exa() == len_normal + 1: #finition ou coins rond ou perfo ou accroche porte, voir lessupport synthétiques
            # Si le segment à l'indice habituel est une couleur, alors le dernier segment est l'option
            if product.get_ref_exa_split()[len_normal-3] in product.get_trad_list_color():
                # alors sans finition
                product.set_color(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_color()
                product.set_lamination("None")
                product.set_selection_lamination()
                #on devra chercher la perfo ou coins rond
                # Vérification Coins arrondis
                if product.get_ref_exa_split()[len_normal-2] in product.get_trad_list_corner():
                    product.set_selection_cut_shape("From 1 to 4 rounded corners") # Ne sert que pour CDV classique en coins
                    product.set_selection_corner(product.get_ref_exa_split()[len_normal-2])

                # Vérification Perforation
                elif product.get_ref_exa_split()[len_normal-2] in product.get_trad_list_perforation():
                    product.set_selection_cut_shape("None")
                    # On estime la valeur par déafaut pour le champs field_perforation
                    product.set_selection_perforation(perforation=product.get_ref_exa_split()[len_normal-3])
            # Sinon, c'est que le segment à l'indice habituel est une finition (pelliculage)
            elif product.get_ref_exa_split()[len_normal-2] in product.get_trad_list_color():
                # alors avec finition
                product.set_color(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_color()
                product.set_lamination(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_lamination()
                product.set_selection_cut_shape("None")

        # CAS 3 : Deux options cumulées (Finition + Coins/Perfo ou Finition Luxe)
        elif product.get_len_ref_exa() == len_normal + 2: #finition et coins rond ou perfo, ou 2 finitions
            product.set_color(product.get_ref_exa_split()[len_normal-2])
            product.set_selection_color()
            product.set_lamination(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_lamination()
            # Gestion des coins arrondis (qui peut forcer un changement de famille d'objet)
            if product.get_ref_exa_split()[len_normal-1] in product.get_trad_list_corner():
                # Attention au SYNTH
                if family in ["CPUB", "CCOR", "CPOS"]:
                    product.get_list_selection_field_size(family +"-CORNER")
                    product.set_selection_size() #Récupère la dimension
                    product.set_url_family(family + "-CORNER")
                    product.set_objectID(family + "-CORNER")
                    product.set_selection_cut_shape("From 1 to 4 rounded corners")
                    product.set_selection_corner(product.get_ref_exa_split()[len_normal-1])
                else:
                    # Cas spécifique pour les supports synthétiques ou cartes classiques
                    if product.get_url_family() == product.get_list_url_family(family+"-SYNTH"):
                        product.set_selection_cut_shape("From 1 to 4 rounded corners")
                        product.set_selection_corner(product.get_ref_exa_split()[len_normal-1])
                    else:
                        product.set_url_family(family + "-CORNER")
                        product.set_objectID(family + "-CORNER")
                        product.set_selection_objectID()
                        product.set_selection_cut_shape("4 rounded corners") # pour famille CDV avec coins ronds, moins cher
            # Gestion de la perforation
            elif product.get_ref_exa_split()[len_normal-1] in product.get_trad_list_perforation():
                product.set_selection_cut_shape("None")
                product.set_selection_perforation(perforation=product.get_ref_exa_split()[len_normal-1])
            # Gestion des finitions LUXE (Vernis 3D, Dorure, etc.)
            elif product.get_ref_exa_split()[len_normal-1] in product.get_trad_list_special_finish_recto() or product.get_ref_exa_split()[len_normal-1] in product.get_trad_list_special_finish_verso():
                product.get_list_selection_field_size(family +"-LUXE")
                product.set_selection_size() #Récupère la dimension
                product.set_url_family(family + "-LUXE")
                product.set_objectID(family + "-LUXE")
                product.set_selection_objectID()
                product.set_finish_special_recto(product.get_ref_exa_split()[len_normal-1])
                product.set_selection_finish_special_recto()
                product.set_finish_color(product.get_ref_exa_split()[len_normal-1])
                product.set_selection_finish_color()
                
                if product.get_ref_exa_split()[len_normal-1] in product.get_trad_list_special_finish_recto():
                    
                    product.set_finish_special_verso("Sans")
                    product.set_selection_finish_special_verso()
                else:
                    product.set_finish_special_verso(product.get_ref_exa_split()[len_normal-1])
                    product.set_selection_finish_special_verso()
                
        # CAS 4 : Finitions multiples (Luxe + Coins arrondis ou Plusieurs finitions Luxe)
        elif product.get_len_ref_exa() == len_normal + 3: #2 finitions et coins rond ou perfo, ou 3 finitions, attention
            product.get_list_selection_field_size(family +"-LUXE")
            product.set_selection_size() #Récupère la dimension
            product.set_url_family(family +"-LUXE")
            product.set_objectID(family +"-LUXE")
            product.set_selection_objectID()
            product.set_color(product.get_ref_exa_split()[len_normal-2])
            product.set_selection_color()
            product.set_lamination(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_lamination()
            two_finishes = "-".join(product.get_ref_exa_split()[len_normal-1:len_normal+1])
            
            # Cas Finition Luxe + Coins arrondis
            if product.get_ref_exa_split()[len_normal] in product.get_trad_list_corner(): #pas d'autres carte en finitons multiples et coins ronds
                product.set_selection_cut_shape("4 rounded corners") # pour famille CDV avec finitions luxe avec coins ronds
                product.set_finish_special_recto(product.get_ref_exa_split()[len_normal-1])
                product.set_selection_finish_special_recto()
                product.set_finish_color(product.get_ref_exa_split()[len_normal-1])
                product.set_selection_finish_color()
                
                if product.get_ref_exa_split()[len_normal-1] in product.get_trad_list_special_finish_recto():
                    product.set_finish_special_verso("Sans")
                    product.set_selection_finish_special_verso()
                else:
                    product.set_finish_special_verso(product.get_ref_exa_split()[len_normal-1])
                    product.set_selection_finish_special_verso()

            # Cas triple finitions ou finitions combinées complexes
            elif two_finishes in product.get_trad_list_special_finish_recto() or two_finishes in product.get_trad_list_special_finish_verso():
                product.set_finish_special_recto(two_finishes)
                product.set_selection_finish_special_recto()
                product.set_finish_color(two_finishes)
                product.set_selection_finish_color()
                
                if two_finishes in product.get_trad_list_special_finish_recto():
                    product.set_finish_special_verso("Sans")
                    product.set_selection_finish_special_verso()
                else:
                    product.set_finish_special_verso(two_finishes)
                    product.set_selection_finish_special_verso()    
            
            # Cas Finition Luxe simple sur une référence longue
            elif product.get_ref_exa_split()[len_normal] in product.get_trad_list_special_finish_recto() or product.get_ref_exa_split()[len_normal-1] in product.get_trad_list_special_finish_verso():
                product.set_finish_special_recto(product.get_ref_exa_split()[len_normal-1])
                product.set_selection_finish_special_recto()
                product.set_finish_color(product.get_ref_exa_split()[len_normal-1])
                product.set_selection_finish_color()
                
                if product.get_ref_exa_split()[len_normal-1] in product.get_trad_list_special_finish_recto():
                    product.set_finish_special_verso("Sans")
                    product.set_selection_finish_special_verso()
                else:
                    product.set_finish_special_verso(product.get_ref_exa_split()[len_normal-1])
                    product.set_selection_finish_special_verso()

        # Validation finale pour l'origine EXA
        if product.get_selection_size() == ""\
            or product.get_selection_substrate() == ""\
            or product.get_selection_color() == "":
            return None, None, product.get_error_log()
        
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
    if product.get_origin_product() == "ing":
        family = product.get_family()
        size = product.get_ref_exa_split()[1]
        
        # Mapping forcé de la famille selon la dimension ING
        if size == "105X148":
            family = "CPOS"
        elif size == "82X128":
            family = "CCOM"
        elif size == "99X210":
            family = "CCOR"
        
        trad_size = product.get_trad_size(size)
        product.set_size(trad_size)
        
        # Gestion de l'orientation
        orientation = product.get_ref_exa_split()[4]
        if orientation == "PORT":
            orientation = "Portrait"
        elif orientation == "LAND":
            orientation = "Landscape"
        elif orientation == "NOOR":
            orientation = "Portrait" # Par défaut pour les formats carrés

        product.set_selection_orientation(orientation)
        product.set_substrate(product.get_ref_exa_paper())
        product.set_selection_substrate()
        # Classification par papier (Classic, Recyclé, Synthétique)
        if product.get_ref_exa_paper() in product.get_list_paper_family("CLASSIC") and product.get_url_family() == "":
            product.get_list_selection_field_size(family +"-CLASSIC")
            product.set_selection_size()
            product.set_url_family(family +"-CLASSIC")
            product.set_objectID(family +"-CLASSIC")
            product.set_selection_objectID()
            if product.get_ref_exa_split()[7] == "ROUND":
                product.set_selection_cut_shape("From 1 to 4 rounded corners")
                product.set_selection_corner(product.get_ref_exa_split()[7])
            else:
                product.set_selection_cut_shape("None")

        elif product.get_ref_exa_paper() in product.get_list_paper_family("RECYCLED") and product.get_url_family() == "":
            product.get_list_selection_field_size(family +"-RECYCLED")
            product.set_selection_size()
            product.set_url_family(family +"-RECYCLED")
            product.set_objectID(family +"-RECYCLED")
            product.set_selection_objectID()
            if product.get_ref_exa_split()[7] == "ROUND":
                product.set_selection_cut_shape("4 rounded corners")
            else:
                product.set_selection_cut_shape("None")
            product.set_selection_perforation(perforation="None")

        elif product.get_ref_exa_paper() in product.get_list_paper_family("SYNTH") and product.get_url_family() == "":
            product.get_list_selection_field_size(family +"-SYNTH")
            product.set_url_family(family +"-SYNTH")
            product.set_objectID(family +"-SYNTH")
            product.set_selection_objectID()
            if product.get_ref_exa_split()[7] == "ROUND":
                product.set_selection_cut_shape("From 1 to 4 rounded corners")
                product.set_selection_corner(product.get_ref_exa_split()[7])
            else:
                product.set_selection_cut_shape("None")

        product.set_color(product.get_ref_exa_split()[6])
        product.set_selection_color()
        

        # --- GESTION DES FINITIONS ING ---
        
        # CAS : Pelliculage simple (ou Encre à gratter)
        if product.get_ref_exa_split()[11] == "NOFINISH2" and product.get_ref_exa_split()[14] == "NOFINISH3":
            lamination = "-".join(product.get_ref_exa_split()[8:11])
            if "COATED-SCRATCH_INK" in lamination:
                # L'encre à gratter bascule le produit en catégorie LUXE
                product.set_url_family(family +"-LUXE")
                product.set_objectID(family +"-LUXE")
                product.set_selection_objectID()
                product.set_finish_special_recto(lamination)
                product.set_selection_finish_special_recto()
                product.set_finish_special_verso("Sans")
                product.set_selection_finish_special_verso()
                if product.get_ref_exa_split()[7] == "ROUND":
                    product.set_selection_cut_shape("4 rounded corners")
            else:
                product.set_lamination(lamination)
                product.set_selection_lamination()
                if product.get_ref_exa_split()[7] == "ROUND":
                    product.set_selection_cut_shape("From 1 to 4 rounded corners")
                    product.set_selection_corner(product.get_ref_exa_split()[7])

        # CAS : Une finition Luxe (Vernis 3D, Dorure...)
        elif product.get_ref_exa_split()[14] == "NOFINISH3":
            product.get_list_selection_field_size(family +"-LUXE")
            product.set_selection_size()
            product.set_url_family(family +"-LUXE")
            product.set_objectID(family +"-LUXE")
            product.set_selection_objectID()
            if product.get_ref_exa_split()[7] == "ROUND":
                product.set_selection_cut_shape("4 rounded corners")
                product.unset_selection_corner()
            
            lamination = "-".join(product.get_ref_exa_split()[11:14])
            second_finish = "-".join(product.get_ref_exa_split()[8:11])
            product.set_finish_special_recto(second_finish)
            product.set_selection_finish_special_recto()

            # Distinction Recto seul ou Recto/Verso
            if second_finish in product.get_trad_list_special_finish_recto():
                product.set_finish_special_verso("Sans")
            else:
                second_finish_v = "-".join(second_finish.split("-")[0:3])
                product.set_finish_special_verso(second_finish_v)
            product.set_selection_finish_special_verso() 

            product.set_finish_color(second_finish)
            product.set_selection_finish_color()
            product.set_lamination(lamination)
            product.set_selection_lamination()


        # CAS : Plusieurs finitions Luxe cumulées
        elif product.get_ref_exa_split()[8] != "NOFINISH":
            product.get_list_selection_field_size(family +"-LUXE")
            product.set_selection_size()
            product.set_url_family(family +"-LUXE")
            product.set_objectID(family +"-LUXE")
            product.set_selection_objectID()
            if product.get_ref_exa_split()[7] == "ROUND":
                product.set_selection_cut_shape("4 rounded corners")
                product.unset_selection_corner()
            
            lamination = "-".join(product.get_ref_exa_split()[14:16])
            product.set_lamination(lamination)
            product.set_selection_lamination()
            
            two_finishes = "-".join(product.get_ref_exa_split()[8:14])
            product.set_finish_special_recto(two_finishes)
            product.set_selection_finish_special_recto()
            
            if two_finishes in product.get_trad_list_special_finish_recto():
                product.set_finish_special_verso("Sans")
            else:
                second_finish_v = "-".join(two_finishes.split("-")[0:3])
                product.set_finish_special_verso(second_finish_v)
            product.set_selection_finish_special_verso() 
            
            product.set_finish_color(two_finishes)
            product.set_selection_finish_color()

        # CAS par défaut (Généralement cartes simples sans finitions complexes)
        else:
            if product.get_ref_exa_split()[7] == "ROUND":
                product.set_selection_cut_shape("4 rounded corners")
                product.unset_selection_corner()
            lamination = "-".join(product.get_ref_exa_split()[8:11])
            product.set_lamination(lamination)
            product.set_selection_lamination()
            
    
    # --- CONSTRUCTION DE L'URL FINALE AVEC TOUS LES PARAMÈTRES ---
    product.set_url_product(
        product.get_url_exa() + product.get_url_family() + "?"
        + product.get_selection_objectID()
        + "#selection:" 
        + product.get_selection_size()
        + product.get_selection_orientation()
        + product.get_selection_cut_shape()
        + product.get_selection_substrate()
        + product.get_selection_color()
        + (product.get_selection_corner() if product.get_ref_exa_is_corner() else "")
        + (product.get_selection_perforation() if (product.get_ref_exa_paper() in product.get_list_paper_family("RECYCLED") or product.get_ref_exa_is_perforation()) else "")
        + (product.get_selection_lamination() if product.get_ref_exa_paper() not in product.get_list_paper_family("RECYCLED") else "")
        + product.get_selection_finish_special_recto()
        + product.get_selection_finish_color()
        + product.get_selection_finish_special_verso()
        + "&Certificate=Sans"
    )
    
    return product.get_url_product(), product.get_url_family()
# ref_exa = "CCOM-350 CM-PSTRV-QRV-UV3DR-ARG CHAUD-NUM-J5"
# ref_exa = "CCOM-350 CM-PMRV-QRV-UVRV-CR-OFF-J4"
# ref_exa = "CCOM-350 CM-PMRV-QRV-UVR-NUM-J4"
# ref_exa = "CCOM-350 CM-QRV-CR-NUM-J4"
# ref_exa = "CCOM-350 CM-PMRV-QRV-CR-NUM-J4"
# ref_exa = "CCOMI-450 INDECH-PMRV-QRV-CR-NUM-J5"
# ref_exa = "CCOM-350 CM-QRV-NUM-J4"
# ref_exa = "CCOM-350 CM-PBRV-QRV-OFF-J5"
# ref_exa = "CCOM-450 CM-PSTR-QRV-NUM-J5"
# ref_exa = "CCOMT-350 CM-PSTRV-QRV-UV3DRV-NUM-J7"
# ref_exa = "CPOS-350 CR BLC-QRV-OFF-J4"
# ref_exa = "BUSICARDECO-54X85-350G-MAT-PORT-2P-QBOTH-ROUND-COATED-GLOSS-FRONT-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "BUSICARD-54X85-350G-RECYCLED-LAND-2P-QBOTH-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "BUSICARD-54X85-350G-RECYCLED-LAND-2P-QBOTH-ROUND-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "BUSICARD-54X85-350G-MAT-LAND-2P-QBOTH-ROUND-UV_SELECT-GLOSS-FRONT-COATED-MAT-BOTH-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "BUSICARD-54X85-350G-MAT-LAND-2P-QBOTH-ROUND-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "BUSICARD-54X85-350G-MAT-LAND-2P-QBOTH-SQUARE-3D_SELECT-GLOSS-FRONT-HOT_GILDING-GOLD-FRONT-SOFTTOUCHCOAT-FRONT-NOOPTION"
# ref_exa = "BUSICARD-54X85-300G-GLOSS-LAND-1P-QFRONT-SQUARE-COATED-SCRATCH_INK-FRONT-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "BUSICARD-54X85-350G-MAT-LAND-2P-QBOTH-SQUARE-3D_SELECT-GLOSS-BOTH-HOT_GILDING-GOLD-FRONT-SOFTTOUCHCOAT-BOTH-NOOPTION"
# ref_exa = "BUSICARD-54X85-350G-MAT-LAND-2P-QBOTH-SQUARE-UV_SELECT-GLOSS-BOTH-COATED-MAT-BOTH-NOFINISH3-NOEFFECT3-NOOPTION"
# ref_exa = "CARD-105X148-350G-MAT-LAND-1P-QFRONT-SQUARE-GLITTER-SILVER-FRONT-COATED-MAT-BOTH-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "CARD-105X148-350G-MAT-LAND-2P-QBOTH-SQUARE-COATED-GLOSS-FRONT-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "CARD-99X210-350G-MAT-LAND-1P-QFRONT-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "CARD-99X210-350G-MAT-LAND-1P-QFRONT-ROUND-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"

# url = Card(ref_exa, "ing")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")