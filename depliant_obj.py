from product import Product
import colored

color_white = colored.fg("white")
color_black = colored.fg("black")
color_red = colored.fg("light_red")
color_green = colored.fg("light_green")

def ConvertSize(value):
    size = value.replace(" ", "")
    size = size.replace(",", ".")
    size = size.replace("cm", "")
    size_split = size.split("x")
    return float(size_split[0]), float(size_split[1])

# Fonction de traitement pour les produits de type "Dépliant"
def Depliants(ref, origin):
    """
    Gère la logique complexe des dépliants (multiples plis, volets, formats ouverts/fermés).
    Le script calcule le format fermé à partir du format ouvert et du type de pli.
    """
    product = Product(ref, origin)
    
    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE EXAPRINT ---
    if product.get_origin_product() == "exa":
        len_normal = 6
        family = product.get_family()
        product.get_list_selection_field_size(family)
        
        # Extraction du format (ex: DEP A3 -> A3)
        size_closed = product.get_ref_exa_split()[0][3:]
        trad_size_closed = product.get_trad_size(size_closed)
        product.set_size(trad_size_closed)
        product.set_selection_size()
        
        # Conversion des dimensions pour calculs ultérieurs
        width_open, height_open = ConvertSize(trad_size_closed)
        min_dim_open = min(width_open, height_open)
        max_dim_open = max(width_open, height_open)
        
        paper = product.get_ref_exa_paper()
        product.set_substrate(paper)
        product.set_selection_substrate()
        product.set_selection_orientation("Landscape Vertical Folding") # Valeur par défaut

        # Classification par famille de papier
        if paper in product.get_list_paper_family("CLASSIC") and product.get_url_family() == "":
            product.set_url_family(family + "-CLASSIC")
            product.set_objectID(family + "-CLASSIC")

        elif paper in product.get_list_paper_family("RECYCLED") and product.get_url_family() == "":
            product.set_url_family(family + "-RECYCLED")
            product.set_objectID(family + "-RECYCLED")

        # Cas spécifique des Plis Complexes (commençant par PLI)
        if product.get_ref_exa().startswith("PLI"):
            product.set_selection_orientation ("Landscape Complex Folding")
            product.set_color(product.get_ref_exa_split()[len_normal-4])
            product.set_selection_color()
            product.set_folding(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_folding()
            product.set_selection_delivery_option(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_nb_volet("Autres", product.get_origin_product())
            
            size_closed = product.get_ref_exa_split()[0][3:]
            trad_size_closed =product.get_trad_size(size_closed)
            product.set_size(trad_size_closed)
            product.set_selection_size()
            
            # Détermination manuelle des dimensions fermées pour les plis complexes
            product.set_selection_folded_width(product.get_ref_exa_split()[0][3:].split("x")[0])
            product.set_selection_folded_height(product.get_ref_exa_split()[0][3:].split("x")[1])

        # Cas 1 : Référence standard sans finitions
        elif product.get_len_ref_exa() == len_normal:
            product.set_color(product.get_ref_exa_split()[len_normal-4])
            product.set_selection_color()
            product.set_folding(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_folding()
            product.set_lamination("None")
            product.set_selection_lamination()
            product.set_selection_delivery_option(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_nb_volet(product.get_ref_exa_split()[len_normal-3], product.get_origin_product())
            
            # Calcul dynamique du format fermé selon le type de pli
            coef_folding = product.get_trad_folding(product.get_ref_exa_split()[len_normal-3])[2]
            folded_width = max_dim_open / coef_folding
            
            # Ajustements techniques spécifiques pour certains types de plis
            if product.get_ref_exa_split()[len_normal-3] in ["2PR", "2RR", "2RR-2PR"]:
                folded_width = folded_width + 0.1 # Compensation pli roulé
            if product.get_ref_exa_split()[len_normal-3] in ["1PC", "1RC"] and folded_width == 14.85:
                folded_width = round(folded_width - 0.05, 1) # Correction rounding A4 -> A5
                
            product.set_selection_folded_width(str(folded_width).replace(".0",""))
            product.set_selection_folded_height(str(min_dim_open).replace(".0",""))
            
        # Cas 2 : Référence avec Finition ou Plis Combinés
        elif product.get_len_ref_exa() == len_normal + 1:
            # Vérification de la présence d'un pelliculage (lamination)
            if product.get_ref_exa_split()[len_normal-4] in product.get_trad_list_lamination():
                product.set_color(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_color()
                product.set_lamination(product.get_ref_exa_split()[len_normal-4])
                product.set_selection_lamination()
                product.set_folding(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_folding()
                product.set_selection_delivery_option(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_nb_volet(product.get_ref_exa_split()[len_normal-2], product.get_origin_product())
                
                coef_folding = product.get_trad_folding(product.get_ref_exa_split()[len_normal-2])[2]
                folded_width = max_dim_open / coef_folding
                if product.get_ref_exa_split()[len_normal-2] in ["2PR", "2RR", "2RR-2PR"]:
                    folded_width = folded_width + 0.1
                if product.get_ref_exa_split()[len_normal-2] in ["1PC", "1RC"] and folded_width == 14.85:
                    folded_width = round(folded_width - 0.05, 1)
                product.set_selection_folded_width(str(folded_width).replace(".0",""))
                product.set_selection_folded_height(str(min_dim_open).replace(".0",""))
            # Cas d'un double pli (ex: 2 plis croisés)
            else:
                two_folds = "-".join(product.get_ref_exa_split()[len_normal-3:len_normal-1])
                if two_folds in product.get_trad_list_folding():
                    product.set_folding(two_folds)
                    product.set_selection_folding()
                    product.set_selection_delivery_option(two_folds)
                    product.set_selection_nb_volet(two_folds, product.get_origin_product())
                    coef_folding = product.get_trad_folding(two_folds)[2]

        # Cas 3 : Deux finitions ou options de pliage multiples
        elif product.get_len_ref_exa() == len_normal + 2:
            if product.get_ref_exa_split()[len_normal-4] in product.get_trad_list_lamination():
                product.set_color(product.get_ref_exa_split()[len_normal-3])
                product.set_selection_color()
                product.set_lamination(product.get_ref_exa_split()[len_normal-4])
                product.set_selection_lamination()
                
                two_folds = "-".join(product.get_ref_exa_split()[len_normal-2:len_normal])
                if two_folds in product.get_trad_list_folding():
                    product.set_folding(two_folds)
                    product.set_selection_folding()
                    product.set_selection_delivery_option(two_folds)
                    product.set_selection_nb_volet(two_folds, product.get_origin_product())
                    coef_folding = product.get_trad_folding(two_folds)[2]
                else:
                    # Bascule en catégorie LUXE si finitions spéciales détectées
                    product.get_url_family(family + "-LUXE")
                    product.get_objectID(family + "-LUXE")
                    product.set_folding(product.get_ref_exa_split()[len_normal-1])
                    product.set_selection_folding()
                    product.set_selection_delivery_option(product.get_ref_exa_split()[len_normal-1])
                    product.set_selection_nb_volet(product.get_ref_exa_split()[len_normal-1])
                    coef_folding = product.get_trad_folding(product.get_ref_exa_split()[len_normal-1])[2]
                    
                    # Gestion du vernis ou de la dorure sur le Recto/Verso
                    if product.get_ref_exa_split()[len_normal-2] in product.get_trad_list_special_finish_front_side():
                        product.set_finish_special_recto(product.get_ref_exa_split()[len_normal-2])
                        product.set_selection_finish_special_recto()
                        product.set_finish_color(product.get_ref_exa_split()[len_normal-2])
                        product.set_selection_finish_color()
                        product.set_finish_special_verso("Sans")
                        product.set_selection_finish_special_verso()
                    else:
                        product.set_finish_special_recto(product.get_ref_exa_split()[len_normal-2])
                        product.set_selection_finish_special_recto()
                        product.set_finish_color(product.get_ref_exa_split()[len_normal-2])
                        product.set_selection_finish_color()
                        product.set_finish_special_verso(product.get_ref_exa_split()[len_normal-2])
                        product.set_selection_finish_special_verso()

                folded_width = max_dim_open / coef_folding
                if product.get_ref_exa_split()[len_normal-1] in ["2PR", "2RR", "2RR-2PR"]:
                    folded_width = folded_width + 0.1
                if product.get_ref_exa_split()[len_normal-1] in ["1PC", "1RC"] and folded_width == 14.85:
                    folded_width = round(folded_width - 0.05, 1)
                product.set_selection_folded_width(str(folded_width).replace(".0",""))
                product.set_selection_folded_height(str(min_dim_open).replace(".0",""))

        # Cas 4 : Trois finitions cumulées (Catégorie LUXE)
        elif product.get_len_ref_exa() == len_normal + 3:
            product.set_color(product.get_ref_exa_split()[len_normal-3])
            product.set_selection_color()
            product.set_lamination(product.get_ref_exa_split()[len_normal-4])
            product.set_selection_lamination()
            
            two_finishes = product.get_ref_exa_split()[len_normal-2] + "-" + product.get_ref_exa_split()[len_normal]
            product.get_url_family(family + "-LUXE")
            product.get_objectID(family + "-LUXE")
            product.set_folding(product.get_ref_exa_split()[len_normal-1])
            product.set_selection_folding()
            product.set_selection_delivery_option(product.get_ref_exa_split()[len_normal-1])
            product.set_selection_nb_volet(product.get_ref_exa_split()[len_normal-1], product.get_origin_product())
            coef_folding = product.get_trad_folding(product.get_ref_exa_split()[len_normal-1])[2]
            
            if two_finishes in product.get_trad_list_special_finish_front_side():
                product.set_finish_special_recto(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_finish_special_recto()
                product.set_finish_color(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_finish_color()
                product.set_finish_special_verso("None")
                product.set_selection_finish_special_verso()
            else:
                product.set_finish_special_recto(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_finish_special_recto()
                product.set_finish_color(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_finish_color()
                product.set_finish_special_verso(product.get_ref_exa_split()[len_normal-2])
                product.set_selection_finish_special_verso()
                
            folded_width = max_dim_open / coef_folding
            if product.get_ref_exa_split()[len_normal-1] in ["2PR", "2RR", "2RR-2PR"]:
                folded_width = folded_width + 0.1
            if product.get_ref_exa_split()[len_normal-1] in ["1PC", "1RC"] and folded_width == 14.85:
                folded_width = round(folded_width - 0.05, 1)
            product.set_selection_folded_width(str(folded_width).replace(".0",""))
            product.set_selection_folded_height(str(min_dim_open).replace(".0",""))

    # --- TRAITEMENT DES RÉFÉRENCES ORIGINE BOUTIQUE (ING) ---
    elif product.get_origin_product() == "ing":
        len_normal = 6
        family = product.get_family()
        product.get_list_selection_field_size(family)
        orientation = product.get_ref_exa_split()[4]
        size_closed = product.get_ref_exa_split()[1]
        
        # Récupération du nombre de pages pour déterminer le nombre de plis
        page = product.get_ref_exa_split()[6]
        page_int = int(page.replace("P", ""))
        fold = product.get_ref_exa_split()[7]
        
        # CALCUL DU FORMAT OUVERT (nécessaire pour la sélection sur Exaprint)
        # On multiplie la largeur (ou hauteur) fermée par le nombre de volets (pages/2)
        if orientation == "PORT":
            width_opened = size_closed.split("X")[1]
            lenght_opened = str(int(size_closed.split("X")[0]) * (int(page_int/2)))
            size_opened = width_opened + "X" + lenght_opened
            trad_size_opened = product.get_trad_size(size_opened)
            width_open, height_open = ConvertSize(trad_size_opened)
            min_dim_open = min(width_open, height_open)
            max_dim_open = max(width_open, height_open)
            product.set_selection_orientation("Landscape Vertical Folding")
        
        elif orientation == "LAND":
            width_opened = size_closed.split("X")[0]
            lenght_opened = str(round(int(size_closed.split("X")[1]) * (page_int/2), 0))
            size_opened = width_opened + "X" + lenght_opened
            trad_size_opened = product.get_trad_size(size_opened)
            width_open, height_open = ConvertSize(trad_size_opened)
            min_dim_open = min(width_open, height_open)
            max_dim_open = max(width_open, height_open)
            product.set_selection_orientation("Landscape Horizontal Folding")
            
        product.set_size(trad_size_opened)
        product.set_selection_size()
        paper = product.get_ref_exa_paper()
        product.set_substrate(paper)
        product.set_selection_substrate()
        

        # Classification par papier
        if paper in product.get_list_paper_family("CLASSIC") and product.get_url_family() == "":
            product.set_url_family(family + "-CLASSIC")
            product.set_objectID(family + "-CLASSIC")

        elif paper in product.get_list_paper_family("RECYCLED") and product.get_url_family() == "":
            product.set_url_family(family + "-RECYCLED")
            product.set_objectID(family + "-RECYCLED")

        # Cas spécifique des Plis de type Carte (Map)
        if product.get_ref_exa().startswith("FOLDMAP"):
            product.set_selection_orientation ("Landscape Complex Folding")
            colo = product.get_ref_exa_split()[5]
            product.set_color(colo)
            product.set_selection_color()
            
            page = product.get_ref_exa_split()[6]
            fold = product.get_ref_exa_split()[7]
            delivery = product.get_ref_exa_split()[18]
            folding_and_delivery = "-".join(product.get_ref_exa_split()[6:9]) + "-" + delivery
            
            product.set_folding(folding_and_delivery)
            product.set_selection_folding()
            product.set_selection_delivery_option(folding_and_delivery)
            product.set_selection_nb_volet("Autres", product.get_origin_product())
            
            # Recalcul des dimensions pour l'envoi
            size_closed = product.get_ref_exa_split()[1]
            width_opened = size_closed.split("X")[1]
            lenght_opened = str(int(size_closed.split("X")[0]) * (int(page_int/2)))
            width_closed = str(int(int(size_closed.split("X")[0]) / 10))
            lenght_closed = str(int(int(size_closed.split("X")[1]) / 10))
            size_opened = width_opened + "X" + lenght_opened
            trad_size_opened = product.get_trad_size(size_opened)
            product.set_size(trad_size_opened)
            product.set_selection_size()
            product.set_selection_folded_width(width_closed)
            product.set_selection_folded_height(lenght_closed)

        # Cas général ING
        else:
            colo = product.get_ref_exa_split()[5]
            product.set_color(colo)
            product.set_selection_color()
            delivery = product.get_ref_exa_split()[18]
            folding = page + "-" + fold
            folding_and_delivery = "-".join(product.get_ref_exa_split()[6:9]) + "-" + delivery
            product.set_folding(folding_and_delivery)
            product.set_selection_folding()
            product.set_selection_delivery_option(folding_and_delivery)

            product.set_selection_nb_volet(folding_and_delivery, product.get_origin_product())
            coef_folding = product.get_trad_folding(folding_and_delivery)[2]
            folded_width = max_dim_open / coef_folding
            
            # Ajustements techniques (Lettre, Simple pli)
            if folding in ["6P-LETTERFOLD", "8P-LETTERFOLD"]:
                folded_width = folded_width + 0.1
            if folding in ["4P-SINGLEFOLD"] and folded_width == 14.85:
                folded_width = round(folded_width - 0.05, 1)
            
            product.set_selection_folded_width(str(folded_width).replace(".0",""))
            product.set_selection_folded_height(str(min_dim_open).replace(".0",""))
            
            # --- GESTION DES FINITIONS ING ---
            
            # Cas : Sans finitions spéciales ou Pelliculage simple
            if "NOFINISH2" in product.get_ref_exa() and "NOFINISH3" in product.get_ref_exa():
                lamination = "-".join(product.get_ref_exa_split()[9:12])
                product.set_lamination(lamination)
                product.set_selection_lamination()
            
            # Cas : Une finition Luxe (Vernis 3D / Dorure)
            elif not "NOFINISH2" in product.get_ref_exa() and "NOFINISH3" in product.get_ref_exa():
                product.set_url_family(family + "-LUXE")
                product.set_objectID(family + "-LUXE")
                lamination = "-".join(product.get_ref_exa_split()[12:15])
                product.set_lamination(lamination)
                product.set_selection_lamination()
                
                two_finishes = "-".join(product.get_ref_exa_split()[9:12])
                if product.get_ref_exa_split()[9:12] in product.get_trad_list_special_finish_front_side():
                    product.set_finish_special_recto(two_finishes)
                    product.set_selection_finish_special_recto()
                    product.set_finish_color(two_finishes)
                    product.set_selection_finish_color()
                    product.set_finish_special_verso("None")
                    product.set_selection_finish_special_verso()
                else:
                    product.set_finish_special_recto(two_finishes)
                    product.set_selection_finish_special_recto()
                    product.set_finish_color(two_finishes)
                    product.set_selection_finish_color()
                    product.set_finish_special_verso(two_finishes)
                    product.set_selection_finish_special_verso()

            # Cas : Plusieurs finitions Luxe cumulées
            elif not "NOFINISH3" in product.get_ref_exa():
                product.set_url_family(family + "-LUXE")
                product.set_objectID(family + "-LUXE")
                lamination  = "-".join(product.get_ref_exa_split()[15:17])
                product.set_lamination(lamination)
                product.set_selection_lamination()
                
                two_finishes = "-".join(product.get_ref_exa_split()[9:15])
                if two_finishes in product.get_trad_list_special_finish_front_side():
                    product.set_finish_special_recto(two_finishes)
                    product.set_selection_finish_special_recto()
                    product.set_finish_color(two_finishes)
                    product.set_selection_finish_color()
                    product.set_finish_special_verso("None")
                    product.set_selection_finish_special_verso()
                else:
                    product.set_finish_special_recto(two_finishes)
                    product.set_selection_finish_special_recto()
                    product.set_finish_color(two_finishes)
                    product.set_selection_finish_color()
                    product.set_finish_special_verso(two_finishes)
                    product.set_selection_finish_special_verso()
            

    if "1LINE" in product.get_ref_exa() or "2LINE" in product.get_ref_exa() or "3LINE" in product.get_ref_exa() or "4LINE" in product.get_ref_exa():
        product.add_error_log(f"{color_red}Flyer avec prédécoupe non prise en charge{color_black}")
        return None, None, product.get_error_log()

    if product.get_selection_size() == ""\
        or product.get_selection_nb_volet() == ""\
        or product.get_selection_folding() == ""\
        or product.get_selection_orientation() == ""\
        or product.get_selection_folded_width() == ""\
        or product.get_selection_folded_height() == ""\
        or product.get_selection_substrate() == ""\
        or product.get_selection_color() == ""\
        or (product.get_selection_lamination() == "" if ("PLI" not in product.get_ref_exa() and "FOLDMAP" not in product.get_ref_exa()) else "")\
        or product.get_selection_delivery_option() == "":
        return None, None, product.get_error_log()



    product.set_url_product(
        product.get_url_exa() + product.get_url_family() + "?"
        + product.get_selection_objectID()
        + "#selection:"
        + product.get_selection_size()
        + product.get_selection_nb_volet()
        + product.get_selection_folding()
        + product.get_selection_orientation()
        + product.get_selection_orientation_custom() #
        + product.get_selection_folded_width()
        + product.get_selection_folded_height()
        + product.get_selection_substrate()
        + product.get_selection_color()
        + product.get_selection_lamination() #
        + product.get_selection_delivery_option()
        + product.get_selection_finish_special_recto()
        + product.get_selection_finish_color()
        + product.get_selection_finish_special_verso()
        + "&Certificate=Sans"
        )
    
    return product.get_url_product(), product.get_url_family()


# ref_exa = "DEPA3-135 CB-QRV-1PC-OFF-J5"
# ref_exa = "DEPA3-170 CB-QRV-1PC-OFF-J5"
# ref_exa = "DEPA3-350 CM-QRV-1RC-OFF-J5"
# ref_exa = "DEPA4-135 CB-QRV-1PC-OFF-J5"
# ref_exa = "DEPA4-90 OFF-QRV-1PC-OFF-J5"
# ref_exa = "DEPA4-135 OFF RECY GRIS-QRV-1PC-OFF-J5"
# ref_exa = "DEPA4-170 CB-QRV-1PC-OFF-J5"
# ref_exa = "DEPA4-350 CM-QRV-1RC-OFF-J5"
# ref_exa = "DEPA5-135 CB-QRV-1PC-OFF-J5"
# ref_exa = "DEP21x21-170 CB-QRV-1PC-OFF-J5"
# ref_exa = "DEPA4-135 CB-QRV-2PR-OFF-J5"
# ref_exa = "DEPA4-170 CB-QRV-2PR-OFF-J5"
# ref_exa = "DEPA3-135 CB-QRV-2PA-OFF-J5"
# ref_exa = "DEPA3-350 CM-PSTRV-QRV-1RC-1PC-OFF-J5"
# ref_exa = "DEP21x21-135 CB-QRV-1PC-OFF-J5"
# ref_exa = "PLI10x19-90 OFF-QRV-5PA+2PR-OFF-J5"
# ref_exa = "DEPA3-350 CM-QRV-1RC-1PC-NUM-J6"
# ref_exa = "FOLDFLYECO-148X210-135G-GLOSS-PORT-QBOTH-4P-SINGLEFOLD-0CREASE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE-DELIVERED_FOLDED"
# ref_exa = "FOLDFLY-148X210-300G-GLOSS-PORT-QBOTH-4P-SINGLEFOLD-1CREASE-COATED-GLOSS-FRONT-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE-DELIVERED_FOLDED"
# ref_exa = "FOLDFLY-148X210-350G-SATIN-PORT-QBOTH-4P-SINGLEFOLD-1CREASE-3D_SELECT-GLOSS-FRONT-HOT_GILDING-GOLD-FRONT-SOFTTOUCHCOAT-FRONT-0LINE-DELIVERED_PLANO"
# ref_exa = "FOLDFLYECO-100X210-135G-GLOSS-PORT-QBOTH-6P-LETTERFOLD-0CREASE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE-DELIVERED_FOLDED"
# ref_exa = "FOLDFLYECO-100X210-135G-GLOSS-PORT-QBOTH-6P-ZFOLD-0CREASE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE-DELIVERED_FOLDED"
# ref_exa = "FOLDFLYECO-105X297-135G-GLOSS-PORT-QBOTH-8P-ZFOLD-0CREASE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE-DELIVERED_FOLDED"
# ref_exa = "FOLDMAP-100X190-90G-OFF-PORT-QBOTH-36P-5ZFOLD_2LETTERFOLD-0CREASE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE-DELIVERED_FOLDED"
# ref_exa = "FOLDMAP-100X150-90G-OFF-PORT-QBOTH-36P-5ZFOLD_2LETTERFOLD-0CREASE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE-DELIVERED_FOLDED"
# import webbrowser
# url = Depliants(ref_exa, "ing")[0]
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")