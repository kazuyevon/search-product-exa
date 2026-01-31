import colored
# Importation des classes spécifiques pour chaque famille de produits
from fly_obj import Flyer
from card_obj  import Card
from depliant_obj import Depliants
from bro_obj  import Brochure
from aff_obj  import Affiche
from tete_obj import TeteLettre
from roll_obj import Rollup
from enveloppe_obj import Enveloppe
from tamp_obj import Tampon
from calendrier_obj import Calendrier
from amal_obj import Amalgame
from chemise_obj import Chemise
from panneau_obj import Panneau
from catalogue_obj  import Catalogue
from brochurespirale_obj import BrochureSpirale

color_white = colored.fg("white")
color_black = colored.fg("black")
color_red = colored.fg("light_red")
color_green = colored.fg("light_green")

# Fonction principale qui orchestre la recherche selon le type de produit
def StartSearchExa(ref_exa, origin, quantity="1"):
    # Normalisation de l'origine de la référence (EXA ou ING)
    origine_ref = str(origin)
    origine_ref = origine_ref.lower().replace(" ", "")

    product = ()
    url_product = ""
    url_family = ""

    # Dispatching : On crée l'objet correspondant à la famille du produit selon le début de la référence
    if ref_exa.startswith("FLY"):
        product = Flyer(ref_exa, origin)
    elif ref_exa.startswith("CCOM") or ref_exa.startswith("CPUB") or ref_exa.startswith("CCOR") or ref_exa.startswith("CPOS") or ref_exa.startswith("BUSICARD") or ref_exa.startswith("CARD"):
        product = Card(ref_exa, origin)
    elif ref_exa.startswith("DEP") or ref_exa.startswith("PLI") or ref_exa.startswith("FOLDFLY") or ref_exa.startswith("FOLDMAP"):
        product = Depliants(ref_exa, origin)
    elif ref_exa.startswith("AFF"):
        product = Affiche(ref_exa, origin)
    elif ref_exa.startswith("TDL") or ref_exa.startswith("LETTERHEAD"):
        product = TeteLettre(ref_exa, origin)
    elif ref_exa.startswith("ROLL") or ref_exa.startswith("ECOROLL"):
        product = Rollup(ref_exa, "ing")
    elif ref_exa.startswith("ENV") or ref_exa.startswith("POCH"):
        product = Enveloppe(ref_exa, origin)
    elif ref_exa.startswith("TAMPON") or ref_exa.startswith("BOUTEILLE") or ref_exa.startswith("ENCREUR") or ref_exa.startswith("STAMP") or ref_exa.startswith("TEXT_PLATE")\
            or ref_exa.startswith("INK_PAD_WOOD") or ref_exa.startswith("BOTTLE_INK") or ref_exa.startswith("REFILL_STAMP"):
        product = Tampon(ref_exa, origin)
    elif ref_exa.startswith("BRCAL") or ref_exa.startswith("CALMUR") or ref_exa.startswith("CALCHEV") or ref_exa.startswith("CALSOUP") or ref_exa.startswith("CALC"):
        product = Calendrier(ref_exa, origin)
    elif ref_exa.startswith("BR") and ("PIQ" in ref_exa or "STAPLE" in ref_exa):
        product = Brochure(ref_exa, origin)
    elif (ref_exa.startswith("BR") and "DOS" in ref_exa) or ref_exa.startswith("PERFECTBIND"):
        product = Catalogue(ref_exa, origin)
    elif (ref_exa.startswith("BR") and "WIREO" in ref_exa) or ref_exa.startswith("BRSPIR"):
        product = BrochureSpirale(ref_exa, origin)
    elif ref_exa.startswith("AMAL"):
        product = Amalgame(ref_exa, origin)
    elif ref_exa.startswith("CHA4") or ref_exa.startswith("CHA5") or ref_exa.startswith("PRESFOLDER"):
        product = Chemise(ref_exa, origin)
    elif ref_exa.startswith("PANEL") or ref_exa.startswith("BUILDING_BOARD"):
        product = Panneau(ref_exa, "ing", quantity)
    elif ref_exa.startswith("PAN"):
        product = Panneau(ref_exa, "exa", quantity)

    result = ""
    # Si un produit a été identifié et instancié
    if len(product) > 0:
        if product and (product[0] is not None or "Erreur" not in product[2]):
            # Récupération de l'URL directe et de la famille
            url_product = str(product[0])
            url_family = str(product[1])

            # --- ANALYSE SPÉCIFIQUE DES OPTIONS SELON LE TYPE DE PRODUIT ---

            # Cas particulier : Cartes de visite avec coins arrondis
            if ((ref_exa.startswith("CCOM") and "-CR-" in ref_exa) or (ref_exa.startswith("BUSICARD") and "ROUND" in ref_exa)) and "coins-arrondis" in url_family:
                result = color_red + "Normalement, CDV Standard avec Coins rond mais moins chère de prendre CDV avec de 1 à 4 coins ronds avec finition pour les commandes manuelles." + "\n"  + color_black
            
            # Cas particulier : Tampons (gestion de la couleur de l'encre)
            elif ref_exa.startswith("TAMPON") or ref_exa.startswith("STAMP") or ref_exa.startswith("ENCREUR") or ref_exa.startswith("BOUTEILLE")\
                or ref_exa.startswith("STAMP") or ref_exa.startswith("TEXT_PLATE") or ref_exa.startswith("REFILL_STAMP")\
                or ref_exa.startswith("INK_PAD_WOOD") or ref_exa.startswith("BOTTLE_INK"):
                result = color_white + "Regarder si J1, RUSH pour RUSH sinon délai normal, " + "\n" + color_black
                if "BLEU" in ref_exa or "BLUE_INK" in ref_exa:
                    result += color_green + "Encre BLEUE" + color_black
                if "VERT" in ref_exa or "GREEN_INK" in ref_exa:
                    result += color_green + "Encre VERTE" + color_black
                if "NE" in ref_exa or "NO_INK" in ref_exa or  "NO_INK" in ref_exa:
                    result += color_green + "Sans encre" + color_black
                if ("RAP" in ref_exa and "NOIR") or "QUICKDRYING_BLACK_INK" in ref_exa:
                    result += color_green + "Encre NOIRE à  séchage rapide" + color_black
                if "NOIR" in ref_exa or "BLACK_INK" in ref_exa:
                    result += color_green + "Encre NOIRE" + color_black
                if "ROUGE" in ref_exa or "RED_INK" in ref_exa:
                    result += color_green + "Encre ROUGE" + color_black
                if "VIOLET" in ref_exa or "VIOLET_INK" in ref_exa:
                    result += color_green + "Encre VIOLETTE" + color_black
                if "BICOLOR" in ref_exa or "BICOLOR_INK" in ref_exa:
                    result += color_green + "Encre BICOLORE" + color_black
                if "JAUNE" in ref_exa or "YELLOW_INK" in ref_exa:
                    result += color_green + "Encre JAUNE" + color_black
                if "TURQUOISE" in ref_exa or "TURQUOISE_INK" in ref_exa:
                    result += color_green + "Encre TURQUOISE" + color_black
                if "BORDEAU" in ref_exa or "BURGUNDY" in ref_exa:
                    result += color_green + "Encre BORDEAU" + color_black
                if "INCOLOR" in ref_exa or "-OR-" in ref_exa or "UV_COLORLESS" in ref_exa:
                    result += color_green + "Encre UV" + color_black
            
            # Cas particulier : Amalgames (gestion complexe des plis, rainages, finitions)
            elif ref_exa.startswith("AMAL"):
                if origine_ref == "exa":
                    epaisseur = int(ref_exa.split("-")[2].split(" ")[0])
                elif origine_ref == "ing":
                    epaisseur = int(ref_exa.split("-")[2].split("-")[0].replace("G", ""))
                # Conditions pour type de papier
                if "90 OFF" in ref_exa or "135 CB" in ref_exa or "135 DM" in ref_exa or "170 CB" in ref_exa or "170 CM" in ref_exa or "80 ADHAR" in ref_exa or "250 DM" in ref_exa or "300 CB" in ref_exa or "350 CM" in ref_exa:
                    result = color_green + "Classique, "
                elif "80 OFF RECY BLC" in ref_exa or "115 CR GRIS" in ref_exa or "135 OFF RECY GRIS" in ref_exa or "250 CR BLC" in ref_exa or "350 CR BLC" in ref_exa:
                    result = color_green + "Classique, " + color_black
                if "QRV" in ref_exa:
                    result += color_green + "Quadri recto verso, " + color_black
                elif "QR" in ref_exa:
                    result += color_green + "Quadri recto, " + color_black

                if "PBR-" in ref_exa:
                    result += color_green + "Pelliculé recto, Brillant" + color_black
                elif "PMR-" in ref_exa:
                    result += "color_green + Pelliculé recto, Mat" + color_black
                    if "PMR-QR-UVR" in ref_exa or "PMRV-QR-UVR":
                        result += color_green + "Vernis sélectif recto" + color_black
                    elif "PMRV-QR-UVRV" in ref_exa:
                        result += color_green + "Vernis sélectif recto verso" + color_black
                elif "PSTR-" in ref_exa:
                    result += color_green + "Pelliculé recto, Mat Soft Touch" + color_black
                elif "PBRV-" in ref_exa:
                    result += color_green + "Pelliculé recto verso, Brillant" + color_black
                elif "PMRV-" in ref_exa:
                    result += color_green + "Pelliculé recto verso, Mat" + color_black
                elif "PSTRV-" in ref_exa:
                    result += color_green + "Pelliculé recto verso, Mat Soft Touch" + color_black


                # Conditions basées sur les codes
                if "1a" in ref_exa.split("-")[1] or ("FLAT" in ref_exa and "-0CREASE-" in ref_exa and "NOPERFO" in ref_exa):
                    if "A1" in ref_exa:
                        if epaisseur < 250:
                            result += color_green + "Non plié, " + color_black
                        else:
                            result += color_green + "Non rainé, " + color_black
                    else:
                        if epaisseur < 250:
                            result += color_green + "Non plié, " + color_black
                        else:
                            result += color_green + "Non rainé, " + color_black
                        result += color_green + "Non perforé, Non prédécoupé, " + color_black

                elif "1b" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    if "A1" in ref_exa:
                        if epaisseur < 250:
                            result += color_green + "Non plié, " + color_black
                        else:
                            result += color_green + "Non rainé, " + color_black
                    else:
                        if epaisseur < 250:
                            result += color_green + "Non plié, " + color_black
                        else:
                            result += color_green + "Non rainé, " + color_black
                        result += color_green + "Non perforé, Non prédécoupé",  + color_black

                elif "2" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-0CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    if epaisseur < 250:
                        result += color_green + "Non plié, " + color_black
                    else:
                        result += color_green + "Non rainé, " + color_black
                    result += color_green + "Avec trou(s) de perforation, Non prédécoupé, " + color_black

                elif "3" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-0CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    if epaisseur < 250:
                        result += color_green + "Non plié, " + color_black
                    else:
                        result += color_green + "Non rainé, " + color_black
                    result += color_green + "Avec trou(s) de perforation, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "4" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-0CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-NOPARALEL_LINE-" in ref_exa):
                    if epaisseur < 250:
                        result += color_green + "Non plié, " + color_black
                    else:
                        result += color_green + "Non rainé, " + color_black
                    result += color_green + "Avec trou(s) de perforation, Ligne(s) de prédécoupe non parallèle(s), " + color_black

                elif "5a" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    if epaisseur < 250:
                        result += color_green + "Non plié, " + color_black
                    else:
                        result += color_green + "Non rainé, " + color_black
                    result += color_green + "Non perforé, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "5b" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    if epaisseur < 250:
                        result += color_green + "Non plié, " + color_black
                    else:
                        result += color_green + "Non rainé, " + color_black
                    result += color_green + "Non perforé, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "6" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-NOPARALEL_LINE-" in ref_exa):
                    if epaisseur < 250:
                        result += color_green + "Non plié, " + color_black
                    else:
                        result += color_green + "Non rainé, " + color_black
                    result += color_green + "Non perforé, Ligne(s) de prédécoupe non parallèle(s), " + color_black

                elif "7a" in ref_exa.split("-")[1] or ("-FOLDED-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    if "A1" in ref_exa:
                        result += color_green + "Plié" + color_black
                    else:
                        result += color_green + "Plié, Non perforé, Non prédécoupé, " + color_black

                elif "7b" in ref_exa.split("-")[1] or ("-FOLDED-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    result += color_green + "Plié, Non perforé, Non prédécoupé, " + color_black

                elif "8" in ref_exa.split("-")[1] or ("-FOLDED-" in ref_exa and "-0CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    result += color_green + "Plié, Avec trou(s) de perforation, Non prédécoupé, " + color_black

                elif "9a" in ref_exa.split("-")[1] or ("-FOLDED-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    result += color_green + "Plié, Non perforé, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "9b" in ref_exa.split("-")[1] or ("-FOLDED-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    result += color_green + "Plié, Non perforé, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "10" in ref_exa.split("-")[1] or ("-FOLDED-" in ref_exa and "-0CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-NOPARALEL_LINE-" in ref_exa):
                    result += color_green + "Plié, Non perforé, Ligne(s) de prédécoupe non parallèle(s), " + color_black

                elif "11" in ref_exa.split("-")[1] or ("-FOLDE-" in ref_exa and "-0CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    result += color_green + "Plié, Avec trou(s) de perforation, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "12" in ref_exa.split("-")[1] or ("-FOLDED-" in ref_exa and "-0CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-NOPARALEL_LINE-" in ref_exa):
                    result += color_green + "Plié, Avec trou(s) de perforation, Ligne(s) de prédécoupe non parallèle(s)",  + color_black

                elif "13a" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-PARALEL_CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) parallèle(s), Non perforé, Non prédécoupé, " + color_black

                elif "13b" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-PARALEL_CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) parallèle(s), Non perforé, Non prédécoupé, " + color_black

                elif "14" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-NOPARALEL_CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) non parallèle(s), Non perforé, Non prédécoupé, " + color_black

                elif "15" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-PARALEL_CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) parallèle(s), Avec trou(s) de perforation, Non prédécoupé, " + color_black

                elif "16" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-NOPARALEL_CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-0LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) non parallèle(s), Avec trou(s) de perforation, Non prédécoupé, " + color_black

                elif "17a" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-PARALEL_CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) parallèle(s), Non perforé, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "17b" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-PARALEL_CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) parallèle(s), Non perforé, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "18" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-NOPARALEL_CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) non parallèle(s), Non perforé, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "19" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-PARALEL_CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-NOPARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) parallèle(s), Non perforé, Ligne(s) de prédécoupe non parallèle(s), " + color_black
                
                elif "20" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-NOPARALEL_CREASE-" in ref_exa and "-NOPERFO-" in ref_exa and "-NOPARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) non parallèle(s), Non perforé, Ligne(s) de prédécoupe non parallèle(s), " + color_black

                elif "21" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-PARALEL_CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) parallèle(s), Avec trou(s) de perforation, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "22" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-NOPARALEL_CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-PARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) non parallèle(s), Avec trou(s) de perforation, Ligne(s) de prédécoupe parallèle(s), " + color_black

                elif "23" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-PARALEL_CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-NOPARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) parallèle(s), Avec trou(s) de perforation, Ligne(s) de prédécoupe non parallèle(s), " + color_black

                elif "24" in ref_exa.split("-")[1] or ("-FLAT-" in ref_exa and "-NOPARALEL_CREASE-" in ref_exa and "-PERFO-" in ref_exa and "-NOPARALEL_LINE-" in ref_exa):
                    result += color_green + "Avec rainage(s) non parallèle(s), Avec trou(s) de perforation, Ligne(s) de prédécoupe non parallèle(s), " + color_black
            
                # Conditions pour le décorticage
                if "DECOR-DECORT" in ref_exa or "TOOL_CUTTING_STRIPPING" in ref_exa:
                    result += color_green + "Avec découpe outil avec décorticage, " + color_black
                    
                elif "DECOR" in ref_exa or "TOOL_CUTTING_NOSTRIPPING" in ref_exa:
                    result += color_green + "Avec découpe outil sans décorticage, " + color_black
                else:
                    result += color_green + "Sans découpe outil, "  + color_black
                
                # Conditions pour la coupe
                if "COUPE FOR" in ref_exa or "_FORMAT" in ref_exa:
                    if origine_ref == "exa":
                        result += color_green + "Coupe au format " + ref_exa.split("-")[0].replace("AMAL","") + ", " + color_black
                    if origine_ref == "ing":    
                        result += color_green + "Coupe au format " + ref_exa.split("-")[1] + ", " + color_black
                elif "COUPE POSE" in ref_exa or "CUSTOM_CUT" in ref_exa:
                    result += color_green + "Coupe chaque pose, " + color_black

                result += color_green + "Sans certification" + color_black + "\n"
            elif ref_exa.startswith("CHA4") or ref_exa.startswith("CHA5"):
                if "QR-" in ref_exa:
                    result += color_green + "Impression extérieure seulement, " + color_black + "\n"
                if "QRV-" in ref_exa:
                    result += color_green + "Impression intérieur et extérieure, " + color_black + "\n"
                if "-AF-" in ref_exa:
                    result += color_green + "Avec fenêtre, " + color_black + "\n"
                else:
                    result += color_green + "Sans fenêtre, " + color_black + "\n"
                if "-IT-" in ref_exa:
                    result += color_green + "Paysage, format italien, " + color_black + "\n"
                if "EH"  in ref_exa:
                    result += color_green + "Encoche CDV Horizontale, " + color_black + "\n"
                if "EV" in ref_exa:
                    result += color_green + "Encoche CDV Verticale, " + color_black + "\n"
                if "SE" in ref_exa:
                    result += color_green + "Sans encoche CDV, " + color_black + "\n"
                if "CE" in ref_exa:
                    result += color_green + "3 volets, 1 rabat sur volet central, " + color_black + "\n"
                if "LA" in ref_exa:
                    result += color_green + "3 volets, 2 rabats sur volet latéral, " + color_black + "\n"
                if "PBR-" in ref_exa:
                    result += color_green + "Pelliculage brillant recto, " + color_black + "\n"
                elif "PMR-" in ref_exa:
                    result += color_green + "Pelliculage mat recto, " + color_black + "\n"
                elif "PBRV-" in ref_exa:
                    result += color_green + "Pelliculage brillant recto verso, " + color_black + "\n"
                elif "PMRV-" in ref_exa:
                    result += color_green + "Pelliculage mat recto verso, " + color_black + "\n"
                elif "PSTR-" in ref_exa:
                    result += color_green + "Pelliculage Soft Touch recto, " + color_black + "\n"
                elif "PSTRV-" in ref_exa:
                    result += color_green + "Pelliculage Soft Touch recto verso, " + color_black + "\n"
                elif "PSR-" in ref_exa:
                    result += color_green + "Pelliculage sablé recto, " + color_black + "\n"
                if "UVR-" in ref_exa:
                    result += color_green + "Vernis sélectif recto" + color_black + "\n"
                if "UVRV-" in ref_exa:
                    result += color_green + "Vernis sélectif recto verso" + color_black + "\n"
                if "UV3DR-" in ref_exa:
                    result += color_green + "Vernis sélectif 3D recto" + color_black + "\n"
                if "OR CHAUD" in ref_exa:
                    result += color_green + "Dorure Or recto" + color_black + "\n"
                if "ARG CHAUD" in ref_exa:
                    result += color_green + "Dorure Argent recto" + color_black + "\n"
            elif ref_exa.startswith("BRA4") or ref_exa.startswith("BRA5") or ref_exa.startswith("BRA6") or ref_exa.startswith("BRB6") or ref_exa.startswith("BR15") or ref_exa.startswith("BR21"):
                result += color_green + "Les brochures suivent une logique : \n" + color_black 
                result += color_green + "si papier interne mat, une préférence de couverture mat est préférable,\n" + color_black 
                result += color_green + "si papier interne brillant, une préférence de couverture mat est préférable,\n" + color_black 
                result += color_green + "si papier interne offset, une préférence de couverture offset est préférable,\n" + color_black 
                result += color_green + "si papier interne recyclé, une préférence de couverture recyclé est préférable,\n" + color_black
                result += color_red + "Ce qui peut entrainer un problême d'accès à la page config de Exaprint.\n" + color_black
                result += color_green + "La finiton est préférable sur couverture papier couché, et même sur couverture couché mat ou demi-mat.\n" + color_black
                result += color_red + "Le nombre de page interne doit être de 8 minimum." + color_black
            elif ref_exa.startswith("PLAQ"):
                if "GN" in ref_exa:
                    result += color_green + "Gravure noire \n" + color_black
                if "GB" in ref_exa:
                    result += color_green + "Gravure blanche \n" + color_black
                if "-TRANS-" in ref_exa:
                    result += color_green + "Gravure transparente \n" + color_black
                if "QBR" in ref_exa:
                    result += color_green + "Quadri + Blanc Sélectif recto \n" + color_black 
                if "QR" in ref_exa:
                    result += color_green + "Quadri recto \n" + color_black
                if "FIX ALU" in ref_exa:
                    result += color_green + "Avec système d'accroche en aluminium (fixé à la plaque) \n" + color_black
            elif ref_exa.startswith("BRCALA4"):
                if "1PERF4 CO" in ref_exa:
                    if "GC" in ref_exa:
                        cover = ref_exa.split("GC")[1]
                    if "PC" in ref_exa:
                        cover = ref_exa.split("PC")[1]
                    if "TB" in cover:
                        result += color_green + "Calendrier pompier : Modèle 3A, Couverture et intérieur en tête-bêche,\n" + color_black
                    elif "TT" in cover:
                        result += color_green + "Calendrier pompier : Modèle 3B, Couverture en tête-tête, Intérieur en tête-bêche,\n" + color_black
                elif "1PERF4 CP" in ref_exa:
                    result += color_green + "Calendrier pompier : Modèle 4, Couverture et intérieur en tête-tête,\n" + color_black
                else: #Pas de perfo
                    if "GC" in ref_exa:
                        cover = ref_exa.split("GC")[1]
                    if "PC" in ref_exa:
                        cover = ref_exa.split("PC")[1]
                    if "TB" in cover:
                        result += color_green + "Calendrier pompier : Modèle 2, Couverture et intérieur en tête-bêche,\n" + color_black
                    elif "TT" in cover:
                        result += color_green + "Calendrier pompier : Modèle 1, Couverture en tête-tête, Intérieur en tête-bêche,\n" + color_black
            elif ref_exa.startswith("CALCHEV"):
                if "30x10" in ref_exa:
                    result += color_green + "Calendrier chevalet : Dimensions 30 x 10 cm,\n" + color_black
                elif "16x15" in ref_exa:
                    result += color_green + "Calendrier chevalet : Dimensions 16 x 15 cm,\n" + color_black
            elif ref_exa.startswith("CALMUR"):
                if "21x30" in ref_exa:
                    result += color_green + "Calendrier mural : Dimensions 321 x 30 cm,\n" + color_black
                elif "30x30" in ref_exa:
                    result += color_green + "Calendrier mural : Dimensions 30 x 30 cm,\n" + color_black
                elif "30x42" in ref_exa:
                    result += color_green + "Calendrier mural : Dimensions 30 x 42 cm,\n" + color_black
            elif ref_exa.startswith("CALSOUP"):
                if "QRV" in ref_exa:
                    result += color_green + "Calendrier souple : en recto verso,\n" + color_black
                else:
                    result += color_green + "Calendrier souple : en recto seul,\n" + color_black
            result += "\n" + color_white + "ça ne tient pas compte du type de livraison ou encore de la quantité" + color_black + "\n"
        else:
            if str(product[2]) != "":
                error_log = str(product[2])
                result = error_log + "\n"
            if "PANEL" in ref_exa or "BUILDING_BOARD" in ref_exa:
                ref_exa_split = ref_exa.split("-")
                no_perfo = ["10PERFO", "12PERFO", "2PERFO", "4PERFO", "6PERFO", "8PERFO", "1PERFO", "4PERFO10MM_CORNERS30EDGE", "4PERFO5MM_CORNERS15EDGE", "4PERFO8MM_CORNERS30EDGE", "PERFO_2_HEAD", "4PERFO_CORNERS", "UP_LEFT_HOLE", "UP_CENTER_HOLE", "UP_RIGHT_HOLE", "PERFO_2_LEFT", "PERFO_4_LEFT", "PERFO_2_RIGHT", "PERFO_4_RIGHT", "PERFO", "OBLONG_14X3", "ROUND_DIAM4.5", "4PERFO4MM_CORNERS20EDGE", "4PERFO6MM_CORNERS20EDGE", "PERFO_OPPOSITE", "PERFO_HEAD", "PERFO2_HEAD_LINK", "PERFO_HEAD_EYELET", "1PERFO4MM", "6PERFO_3LEFT_3RIGHT", "6PERFO_3UP_3DOWN", "8PERFO_4CORNERS_1MID_EACHSIDE", "PERFO_BINDING_SIDE", "2PERFO5MM_HEADCORNERS15EDGE", "4PERFO6MM_CORNERS30EDGE", "4PERFO3MM_CORNERS35EDGE", "1PERFO6MM", "2PERFO5MM_CORNERS15EDGE", "2PERFO_HEAD"]
                perfo = [segment for segment in ref_exa_split if "PERFO" in segment][0]
                if (perfo == "2PERFO_HEAD" or perfo == "4PERFO_CORNERS") and "KIBOX" in ref_exa:
                    pass
                elif perfo in no_perfo:
                    result += color_red + "Exaprint ne propose pas de perforation sur ses panneaux hormis le Kibox quon n'a pas" + color_black
                if "BUILDING_BOARD" in ref_exa:
                    bord = [segment for segment in ref_exa_split if "EDGE" in segment][0]
                    if bord == "EDGE_EDGE":
                        result += color_red + "Exaprint imprime ses panneaux de chantier (construire) en bord tournant, visuel n'allant pas jusqu'au bord" + color_black
            result += color_white + "Produit non géré encore ou impossible" + color_black

        return ref_exa, url_product, result

    # Cas où la configuration n'est pas trouvée ou gérée
    url_product = color_red + "pas de lien" + color_black
    result = color_red + "Config non gérée" + color_black
    return ref_exa, url_product, result


# ref_exa = "FLY14x14-90 CB-QR-OFF-J4"
# ref_exa = "FLY14x14-90 CB-QR-OFF-J4"
# ref_exa = "FLY14x14-250 DM-PMR-QR-OFF-J4"
# ref_exa = "FLYCUT-300 CB-QRV-PORTE GM-OFF-J4"
# ref_exa = "CCOM-350 CM-PSTRV-QRV-UV3DR-ARG CHAUD-NUM-J5"
# ref_exa = "CCOM-350 CM-PMRV-QRV-UVRV-CR-OFF-J4"
# ref_exa = "CCOM-350 CM-PMRV-QR-UVR-NUM-J4"
# ref_exa = "CCOM-350 CM-QRV-CR-NUM-J4"
# ref_exa = "CPOS-350 CM-PSTRV-QRV-NUM-J3"
# ref_exa = "CCOM-350 CM-PMR-QRV-CR-NUM-J4"
# ref_exa = "CCOMT-350 CM-PSTRV-QRV-UV3DRV-NUM-J7"
# ref_exa = "TAMPON DATEUR-2160RL-NE-J3"
# ref_exa = "TAMPON DATEUR-2166RL-NE-J3"
# ref_exa = "AMALA2 - 21-350 CM-PSTR-QRV-RAIN-PRED-DECOR-COUPE FOR-OFF-J6"
# ref_exa = "AMALA2 - 21-350 CM-PSTR-QRV-RAIN-PRED-DECOR-COUPE FOR-OFF-J6"
# ref_exa = "AMALA4 - 16-300 CB-PSTR-QRV-DECOR-DECORT-COUPE POSE-OFF-J6"
# ref_exa = "AMALA4 - 9a-135 OFF RECY GRIS-QR-PLIAGE-PRED-COUPE POSE-OFF-J6"
# ref_exa = "AMALA3 - 5a-135 CB-QR-PRED-COUPE POSE-OFF-J6"
# ref_exa = "AMALA1 - 7a-135 CB-QRV-PLIAGE-COUPE POSE-OFF-J6"
# ref_exa = "AMALGAMBOARD-210X297-135G-GLOSS-QBOTH-FLAT-0CREASE-PERFO-0LINE-A4_FORMAT-TOOL_CUTTING_NOSTRIPPING-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2"
# ref_exa = "CHA4-2V-350 CB-PBR-QR-CH2VDREH-OFF-J5"
# ref_exa = "CHA4-2V-350 CM-PMR-QR-UVR-CH2VDREH-OFF-J5"
# ref_exa = "CHA4-2V-AF-350 CB-PBR-QR-CH2VDRAFEH-OFF-J5"
# ref_exa = "CHA4-2V-IT-350 CB-PBR-QR-CH2VDRITEH-OFF-J5"
# ref_exa = "PANEL-NOCATEGORY-400X600-10MM-KAPA_LINE-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-NOPERFO-NOFIXING-PICTURE"
# ref_exa = "PANEL-NOCATEGORY-400X600-10MM-KAPA_LINE-QFRONT-STRAIGHT-NOSUPPORT-NOFINISH-NOEYE-4PERFO-NOFIXING-PICTURE"
# ref_exa = "BUILDING_BOARD-800X1200-3.5MM-AKILUX-QBOTH-STRAIGHT-NOFINISH-NOEYE-NOPERFO-NOFIXING-EDGE_EDGE"
# ref_exa = "BUILDING_BOARD-800X1200-3.5MM-AKILUX-QBOTH-STRAIGHT-NOFINISH-NOEYE-NOPERFO-NOFIXING-TURN_EDGE"
# ref_exa = "BRCALA4-12p-135 CB-QRV-TB-1PERF4 CO-PIQ-GC-+ 4p-300 CB-QRV-TB-PBR-NUM-J6"
# ref_exa = "PRESFOLDER-2FLAPS_FOLDER-210X297-350G-MAT-PORT-1P-QFRONT-2CREASE-5MM-NOWINDOW-NOSLOT-NOPOCKET_CARD-NOTRI_POCKET-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-NOOPTION"
# ref_exa = "FOLDFLYECO-100X210-135G-GLOSS-PORT-QBOTH-6P-ZFOLD-0CREASE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-0LINE-DELIVERED_FOLDED"
# ref_exa = "INK_PAD_WOOD-70X110-BLACK_INK-NOVISUAL"
# ref_exa = "BOTTLE_INK-EOS_RED_INK-25ML"
# ref_exa = "STAMP-WOOD_15X40-WOOD-NO_INK-CUSTOM_VISUAL-STAMP_TEXTPLATE"
# ref_exa = "STAMP-2160_RL-RED_BLACK_BOX-RED_INK-LINEOFTEXTE_DATE-ENTIRE_KIT"
# ref_exa = "REFILL_STAMP-S160_L2-NOBOX-GREEN_INK-NOVISUAL-INK_PAD"
# ref_exa = "STAMP-EOS_120-BLACK_GREY_BLUE_BOX-VIOLET_INK-CUSTOM_VISUAL-ENTIRE_KIT"
# ref_exa = "REFILL_STAMP-B6_METAL-NOBOX-RED_INK-NOVISUAL-INK_PAD"
# ref_exa = "STAMP-CL_2400-BLACK_GREY_RED_BOX-VIOLET_INK-CUSTOM_VISUAL-ENTIRE_KIT"
# ref_exa = "REFILL_STAMP-CL_2300-NOBOX-NO_INK-NOVISUAL-INK_PAD"
# ref_exa = "REFILL_STAMP-EL_3900-NOBOX-RED_INK-NOVISUAL-INK_PAD"
# ref_exa = "STAMP-PO_55-BLACK_BOX-GREEN_INK-CUSTOM_VISUAL-ENTIRE_KIT"
# ref_exa = "REFILL_STAMP-S160_L2-NOBOX-GREEN_INK-NOVISUAL-INK_PAD"
# ref_exa = "FLY-99X210-90G-OFF-PORT-1P-QFRONT-SQUARE-NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3-1LINE"
# ref_exa = "BRSTAPLE-148X148-135G-GLOSS-NOOR-QBOTH-8P-WITHCOVER-4P_COVER-300G-GLOSS-QBOTH-STAPLE-1CREASE-0LINE-COATED-GLOSS-COVER_OUTER_PAGES-COVER_NOFINISH2-COVER_NOEFFECT2-COVER_NOPAGE2"
# ref_exa = "PERFECTBIND-210X297-135G-GLOSS-PORT-QBOTH-48P-WITHCOVER-4P_COVER-300G-GLOSS-QBOTH-PERFECT-COATED-MAT-COVER_OUTER_PAGES-COVER_NOFINISH2-COVER_NOEFFECT2-COVER_NOPAGE2"
# ref_exa = "PAN30x40-555 OUT-QR-NUM-J4"

# Test
# value = StartSearchExa(ref_exa, "exa")
# ref_exa, url_product,  result = value
# print(ref_exa)
# print(url_product)
# print(result)