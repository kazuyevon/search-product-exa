# Classement des papiers par familles techniques pour les références d'origine Exaprint.
# Permet de regrouper les supports (Classic, Recyclé, Luxe, etc.) pour la logique de sélection.
def List_paper_family(): 
    list_paper = {
        "CLASSIC":["90 OFF", "135 CB", "135 DM", "170 CB", "170 DM", "250 DM", "300 CB", "350 CM", "350 DM", "400 BRIS", "450 CM", "450 DM", "90 CB", "250 BRIS", "90 OFLA"],
        "RECYCLED":["80 OFF RECY BLC", "115 CR GRIS", "135 OFF RECY GRIS", "250 CR BLC", "350 CR BLC", "320 XTS"],
        "LUXE":["350 DM"],
        "CREATION":["250 AGRUME", "250 KIWI", "250 MAIS", "250 OLIVE", "250 RAISIN", "250 REMAKE", "285 STARD"],
        "FORME":["300 CB",  "350 DM", "450 INDECH"],
        "SYNTH":["170 YUPO", "230 INDECH", "450 INDECH"],
        "ROLL":["270 TISM1", "PVC DOSGRIS", "300 TOIL NOIR", "300 BIOTEX", "260 TM1", "280 COTON"],
        "LBAN":["510 BACHE", "JETUP BC"],
        "XBAN":["PVC DOSGRIS", "280 DOS GRIS", "500 EXPO", "500 BACHE"],

    }
    return list_paper

# Liste des papiers disponibles spécifiquement pour les couvertures (Brochures, Catalogues).
def List_cover_paper_family():
    list_cover_paper = {
        "CLASSIC":["250 CB", "250 DM", "300 CB", "300 DM", "300 OFF", "250 CR RECY BLC", "350 CR RECY BLC"]
    }

    return list_cover_paper

