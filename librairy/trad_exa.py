# Fonction centrale de traduction pour les références d'origine Exaprint.
# Elle retourne des dictionnaires de correspondance selon la clé technique demandée.
def Trad(key):
    # Dictionnaire des formats standard (Flyers, Cartes, etc.)
    if key == "size":
        trad_size = {
            # Flyer
            "A5": "14,8 x 21 cm",
            "A4": "21 x 29,7 cm",
            "B6": "9,9 x 21 cm",
            "A6": "10,5 x 14,8 cm",
            "A7": "7,4 x 10,5 cm",
            "14x14": "14 x 14 cm",
            "A3": "29,7 x 42 cm",
            "15x15": "14,8 x 14,8 cm",
            "21x21": "21 x 21 cm",

            # Flycut
            "PORTE GM":"Door hanger L",
            "PORTE PM":"Door hanger S",
            "RETRO":"Car mirror hanger",
            "ROND":"Circle",
            # Carte
            "CCOM":"8,5 x 5,4 cm",
            "CPUB":"8,2 x 12,8 cm",
            "CCOR":"9,9 x 21 cm",
            "CPOS":"10,5 x 14,8 cm",
            # Dépliant
            "21x21": "21 x 21 cm",
            "A2":"42 x 59,4 cm",
            "63x30":"63 x 29,7 cm",
            "45x21":"44,4 x 21 cm",
            "63x21":"63 x 21 cm",
            "42x15":"42 x 14,8 cm",
            "10x15":"60 x 44,8 cm",
            "10x19":"60 x 58,8 cm",
            "35x50":"35 x 50 cm",
            #"A2":"A2",
            "50x70":"50 x 70 cm",
            "60x80":"A1",
            "70x100":"70 x 100 cm",
            "80x120":"80 x 120 cm",
            "89x128":"89,5 x 128 cm",
            "120x160":"120 x 160 cm",
            "120x176":"120 x 176 cm",
            "240x160":"240 x 160 cm",
            "320x240":"320 x 240 cm", 
            "4x3":"400 x 300 cm",
            #Tête de lettre
            "TDL":"21 x 29,7 cm"
            
        }
        return trad_size
    if key == "size_br":
        trad_size_br = {
            # Flyer
            "A5": "A5",
            "A4": "A4",
            "B6": "B6",
            "A6": "A6",
            "15x15": "14,8 x 14,8",
            "21x21": "21 x 21"
        }
        return trad_size_br

    if key == "size_roll": # roll-up et banner
        trad_size_roll = {
            # Roll-up
        "84":"84 x 204 cm",
        "119":"119 x 204 cm",
        "149":"149 x 204 cm",
        "99":"99 x 204 cm",
        "DBLE":"84 x 204 cm",
        "198":"198 x 204 cm",
        "EXT":"85 x 202 cm",
        "EVOL":"84 x 204 cm",
        "80":"80 x 210 cm",
        "200x250":"200 x 250 cm",
        "200x300":"200 x 300 cm",
        "CARTON":"78,5 x 200 cm",
        "A3":"A3",
        "A4":"A4",
        "160":"60 x 160 cm",
        "180":"70 x 180 cm",
        "200":"80 x 200 cm",
        "160EXT":"60 x 160 cm",
        "BOIS":"80 x 190 cm"
        }
        return trad_size_roll
    
    elif key == "size_panel":
        trad_size_panel = {
            #Panneau
            "20x30":"20 x 30 cm",
            "30x40":"30 x 40 cm",
            "40x60":"40 x 60 cm",
            "50x70":"50 x 70 cm",
            "60x80":"60 x 80 cm",
            "70x100":"70 x 100 cm",
            "80x120":"80 x 120 cm"
        }
        return trad_size_panel

    # Traduction de la colorimétrie (ex: QR -> 4/0 CMYK)
    elif key == "color":
        trad_color = {
            "QR":"4/0 - CMYK",
            "QRV":"4/4 - CMYK/CMYK",
            "NR":"1/0 - BLACK",
            "NRV":"1/1 - BLACK/BLACK"
        }
        return trad_color
    
    elif key == "impression":
        trad_impression = {
            "QR":"Quadri recto",
            "QRV":"Quadri recto verso",
            "2ID-QRV":"Quadri recto verso - 2 faces identiques",
            "2DIF-QRV":"Quadri recto verso - 2 faces différentes",
            "QR 1FLUOR":"Quadri + 1 couleur fluo recto",
            "QR 2FLUOR":"Quadri + 2 couleurs fluo recto",
            "QR 3FLUOR": "Quadri + 3 couleurs fluo recto",
            "QR 4FLUOR":"Quadri + 4 couleurs fluo recto"
        }
        return trad_impression
    
    # Traduction des types de papiers/supports
    elif key == "paper":
        trad_paper = {
            "90 OFF": "Classic Uncoated 90gsm",
            "90 CB": "Classic gloss 90gsm",
            "135 CB": "Classic gloss 135gsm",
            "170 CB": "Classic gloss 170gsm",
            "300 CB": "Classic gloss 300gsm",
            "135 DM": "Classic demimatt 135gsm",
            "170 DM": "Classic demimatt 170gsm",
            "250 DM": "Classic demimatt 250gsm",
            "350 DM": "Classic demimatt 350gsm",
            "350 CM": "Classic demimatt 350gsm",
            "450 CM": "Classic demimatt 450gsm",
            "250 BRIS": "Bristol smooth 250gsm",
            "400 BRIS": "Bristol smooth 400gsm",
            "80 OFF RECY BLC":"White recycled uncoated 80 gsm",
            "115 CR GRIS":"Unbleached recycled coated smooth 115 gsm",
            "130 CR RECY BLC":"White recycled coated smooth 130 gsm",
            "135 OFF RECY GRIS":"Unbleached recycled uncoated smooth 135 gsm", 
            "250 CR BLC":"Recycled coated smooth 250gsm", 
            "350 CR BLC":"Recycled coated smooth 350gsm",
            "170 YUPO":"Yupo Tako 170gsm",
            "230 INDECH":"Tear proof 230gsm",
            "450 INDECH":"Tear proof 450gsm",
            "90 OFLA": "Classic Uncoated 90gsm",
            # ROll-up
            "270 TISM1":"270g tissu polyester M1",
            # "":"375g bâche blanche PVC dos noir B1",
            # "":"450g bâche frontlit laminée PVC B1",
            # "":"450g bâche blanche PVC dos noir B1",
            "PVC DOSGRIS":"PVC dos gris", # 195µ PVC dos gris
            "375 DOSNOIR":"375g bâche blanche PVC dos noir B1",
            "450 BACHE M1":"450g bâche frontlit laminée PVC B1",
            "450 DOSNOIR":"450g bâche blanche PVC dos noir B1",
            # "JET UP":"",
            # "300 TRANS":"",
            # "200 PP RECY DOS GRIS":"",
            "300 TOIL NOIR":"300g toile polyester dos noir",
            "300 BIOTEX":"300g toile sans PVC dos gris M1",
            "260 TM1":"260g tissu polyester sans PVC M1",
            "280 COTON":"280g tissu blanc dos gris M1",
            "280 DOS GRIS":"280g sans PVC M1 dos gris",
            # "500 EXPO":"",
            "500 BACHE":"500g bâche PVC",
            "510 BACHE":"510g bâche",
            "JETUP BC":"300g Tissu polyester sans PVC M1"

        }
        return trad_paper
    
    elif key == "paper_br":
        trad_paper_br = {
            "90 OFF": "Classic Uncoated 90 gsm",
            "90 CB": "Classic gloss 90 gsm",
            "90G DM": "Classic demimatt 90 gsm",
            "90G CM": "Classic demimatt 90 gsm",
            "120 OFF": "Classic Uncoated 120 gsm",
            "135 CB": "Classic gloss 135 gsm",
            "170 CB": "Classic gloss 170 gsm",
            "135 DM": "Classic demimatt 135 gsm",
            "170 DM": "Classic demimatt 170 gsm",
            "80 OFF RECY BLC":"White recycled uncoated 80 gsm",
            "115 CR GRIS":"Unbleached recycled coated smooth 115 gsm",
            "130 CR RECY BLC":"White recycled coated smooth 130 gsm",
            "135 OFF RECY GRIS":"Unbleached recycled uncoated smooth 135 gsm"
        }
        return trad_paper_br
    
    elif key == "paper_aff":
        trad_paper_aff = {
            "90 OFF": "Classic Uncoated 90g",
            "135 CB": "Classic gloss 135g",
            "135 DM": "Classic demimatt 135g",
            "170 CB": "Classic gloss 170g",
            "170 DM": "Classic demimatt 170g",
            "150 DM": "Classic demimatt 150g",
            "120g REH BLEU":"Blueback REH 120g",
            "90 VFLUO":"Neon green uncoated 90g",
            "90 JFLUO":"Neon yellow uncoated 90g",
            "90 OFLUO":"Neon otange uncoated 90g",
            "115 CR GRIS":"Unbleached recycled coated smooth 115 g",
            "135 OFF RECY GRIS":"Unbleached recycled uncoated smooth 135 g"
        }
        return trad_paper_aff
    
    elif key == "paper_panneau":
        trad_paper_panneau = {
            "AKYLUX 3,5": "Polypropylène alvéolaire 3,5 mm",
            "AKYLUX 5": "Polypropylène alvéolaire 5 mm",

            "ALUDIBOND": "Dibond® 3 mm",

            # "":"Forex® 3 mm", #Indispo
            # "":"Forex® 5 mm", #Indispo
            # "":"Forex® 10 mm", #Indispo
            "555 OUT":"Carton outdoor",

            "PVC 3":"PVC expansé recyclé 3 mm",
            "PVC 5":"PVC expansé recyclé 5 mm",
            "PVC 10":"PVC expansé recyclé 10 mm",
            "ACRY":"",
            "ALU":"",
            "ALU A":"",
            "VERRE":"",
            "VERRE BLC":"",
            "LAITON":"",
            "PLEXI":"",
            "PLEXY T":"Plexy transparent",

        }
        return trad_paper_panneau

    elif key == "fond_panneau":
        trad_fond_panneau = {
            "FDALU":"",
            "FDARB":"",
            "FDARM":"",
            "FDBLANC":"",
            "FDBLEU":"",
            "FDBLEUAZ":"",
            "FDBRONZ":"",
            "FDCUIVREB":"",
            "FDDORE":"",
            "FDGRISCL":"",
            "FDGRISF":"",
            "FDJAUNE":"",
            "FDNOIRB":"",
            "FDNOIRM":"",
            "FDORANGE":"",
            "FDORB":"",
            "FDORM":"",
            "FDROSE":"",
            "FDROUGE":"",
            "FDVERT":"",
            "FDVERTF":"",
            "FDLAITON":"",
            "FDTRANS":""
        }
        return trad_fond_panneau


    elif key == "cover_paper":
        trad_paper_cover = {
             "250 CB":"Classic gloss 250 gsm", 
             "250 DM":"Classic demimatt 250 gsm", 
             "300 CB":"Classic Gloss 300 gsm", 
             "300 DM":"Classic Demimatt 300 gsm", 
             "300 OFF":"Uncoated 300 gsm", 
             "250 CR RECY BLC":"Recycled coated smooth 250 gsm", 
             "350 CR RECY BLC":"Recycled coated smooth 350 gsm"
        }
        return trad_paper_cover
    
    # Traduction des types de pelliculage
    elif key == "lamination":
        trad_lamination = {
            "PBR": "Single sided Gloss",
            "PMR": "Single sided Matt",
            "PSTR": "Single sided Soft Touch Matt",
            "PBRV": "Double sided Gloss",
            "PMRV": "Double sided Matt",
            "PSTRV": "Double sided Soft Touch Matt",
            "UVR": "Sélectif recto",
            "None": "None"
        }
        return trad_lamination
    elif key == "pelliculage_panneau":
        trad_pelliculage_panneau = {
            "PBR":"Brillant recto",
            "PMR":"Mat recto",
            "":"Sans"
        }
        return trad_pelliculage_panneau
    elif key == "cover_lamination":
        trad_cover_lamination = {
            "PBR": "Gloss",
            "PMR": "Matt",
            "PSTR": "Soft Touch",
            "PSR":"Sand",
            "PMA":"Matt anti microbial"
        }
        return trad_cover_lamination
    
    elif key == "special_finish_recto":
        trad_special_finish_recto = {
            "UVR":["Vernis sélectif 2D", "None"],
            "UV3DR":["Vernis sélectif 3D", "None"],
            "ARG CHAUD":["Dorure à chaud", "Silver gloss"],
            "OR CHAUD":["Dorure à chaud", "Gold gloss"],
            "BLEU":["Dorure à chaud", "Blue"],
            "CUIVRE":["Dorure à chaud", "Copper"],
            "OR":["Dorure à chaud", "Gold gloss"], # à vérifier
            "HOLO":["Dorure à chaud", "Holographic"],
            "PINK":["Dorure à chaud", "Pink"],
            "ROUGE":["Dorure à chaud", "Red"],
            "SILVER MAT":["Dorure à chaud", "Silver mat"], # à vérifier
            "VERT":["Dorure à chaud", "Green"],
            "PAILOR R":["Vernis sélectif paillette", "Gold"],
            "PAILARG R":["Vernis sélectif paillette", "Silver"],
            
            #Dorure à chaud + vernis sélectif 3D
            "UV3DR-OR CHAUD":["Dorure à chaud + vernis sélectif 3D", "Gold gloss"],
            "UV3DR-ARG CHAUD":["Dorure à chaud + vernis sélectif 3D", "Silver gloss"],
            "UV3DR-CUIVRE":["Dorure à chaud + vernis sélectif 3D", "Copper"],
            "UV3DR-BLEU":["Dorure à chaud + vernis sélectif 3D", "Blue"],
            "UV3DR-OR":["Dorure à chaud + vernis sélectif 3D", "Gold gloss"], # à vérifier
            "UV3DR-HOLO":["Dorure à chaud + vernis sélectif 3D", "Holographic"],
            "UV3DR-PINK":["Dorure à chaud + vernis sélectif 3D", "Pink"],
            "UV3DR-Rouge":["Dorure à chaud + vernis sélectif 3D", "Red"],
            "UV3DR-SILVER MAT":["Dorure à chaud + vernis sélectif 3D", "Silver matt"],
            "UV3DR-VERT":["Dorure à chaud + vernis sélectif 3D", "Green"],
            "GRAT":["Encre à gratter", "None"],
            "Sans":["", "None"],
            "Blanc":["", "Blanc"]
        }
        return trad_special_finish_recto
    
    elif key == "special_finish_verso":
        trad_special_finish_verso = {
            "UVRV":["Vernis sélectif 2D", "None"],
            "UV3DRV":["Vernis sélectif 3D", "None"], 
            "PAILOR RV":["Vernis sélectif paillette", "Gold"],
            "PAILARG RV":["Vernis sélectif paillette", "Silver"],
            "UV3DRV-OR CHAUD":["Dorure à chaud + vernis sélectif 3D", "Gold gloss"],
            "UV3DRV-ARG CHAUD":["Dorure à chaud + vernis sélectif 3D", "Silver gloss"],
            "UV3DRV-CUIVRE":["Dorure à chaud + vernis sélectif 3D", "Copper"],
            "UV3DRV-BLEU":["Dorure à chaud + vernis sélectif 3D", "Blue"],
            "UV3DRV-OR":["Dorure à chaud + vernis sélectif 3D", "Gold gloss"], # à vérifier
            "UV3DRV-HOLO":["Dorure à chaud + vernis sélectif 3D", "Holographic"],
            "UV3DRV-PINK":["Dorure à chaud + vernis sélectif 3D", "Pink"],
            "UV3DRV-Rouge":["Dorure à chaud + vernis sélectif 3D", "Red"],
            "UV3DRV-SILVER MAT":["Dorure à chaud + vernis sélectif 3D", "Silver matt"],
            "UV3DRV-VERT":["Dorure à chaud + vernis sélectif 3D", "Green"],
            "None":["", "None"]
        }
        return trad_special_finish_verso
    
    # Dépliant
    elif key == "special_finish_front_side":
        trad_special_finish_front_side = {
            "UVR":["2D selective varnish", "None"],
            "UV3DR":["3D selective varnish", "None"],
            "ARG CHAUD":["Hot foil", "Silver gloss"],
            "OR CHAUD":["Hot foil", "Gold gloss"],
            "BLEU":["Hot foil", "Blue"],
            "CUIVRE":["Hot foil", "Copper"],
            "OR":["Hot foil", "Gold gloss"], # à vérifier
            "HOLO":["Hot foil", "Holographic"],
            "PINK":["Hot foil", "Pink"],
            "ROUGE":["Hot foil", "Red"],
            "SILVER MAT":["Hot foil", "Silver mat"],
            "GOLD MAT":["Hot foil", "Gold mat"],
            "VERT":["Hot foil", "Green"],
            "PAILOR R":["Selective glitter varnish", "Gold"],
            "PAILARG R":["Selective glitter varnish", "Silver"],
            
            #Dorure à chaud + vernis sélectif 3D
            "UV3DR-OR CHAUD":["Hot foil + 3D selective varnish", "Gold gloss"],
            "UV3DR-ARG CHAUD":["Hot foil + 3D selective varnish", "Silver gloss"],
            "UV3DR-CUIVRE":["Hot foil + 3D selective varnish", "Copper"],
            "UV3DR-BLEU":["Hot foil + 3D selective varnish", "Blue"],
            "UV3DR-OR":["Hot foil + 3D selective varnish", "Gold gloss"], # à vérifier
            "UV3DR-HOLO":["Hot foil + 3D selective varnish", "Holographic"],
            "UV3DR-PINK":["Hot foil + 3D selective varnish", "Pink"],
            "UV3DR-Rouge":["Hot foil + 3D selective varnish", "Red"],
            "UV3DR-SILVER MAT":["Hot foil + 3D selective varnish", "Silver matt"],
            "UV3DR-VERT":["Hot foil + 3D selective varnish", "Green"]
        }
        return trad_special_finish_front_side
    
    # Dépliant
    elif key == "special_finish_back_side":
        trad_special_finish_back_side = {
            "UVRV":["2D selective varnish", "None"],
            "UV3DRV":["3D selective varnish", "None"], 
            "PAILOR RV":["Selective glitter varnish", "Gold"],
            "PAILARG RV":["Selective glitter varnish", "Silver"],
            "UV3DRV-OR CHAUD":["Hot foil + 3D selective varnish", "Gold gloss"],
            "UV3DRV-ARG CHAUD":["Hot foil + 3D selective varnish", "Silver gloss"],
            "UV3DRV-CUIVRE":["Hot foil + 3D selective varnish", "Copper"],
            "UV3DRV-BLEU":["Hot foil + 3D selective varnish", "Blue"],
            "UV3DRV-OR":["Hot foil + 3D selective varnish", "Gold gloss"], # à vérifier
            "UV3DRV-HOLO":["Hot foil + 3D selective varnish", "Holographic"],
            "UV3DRV-PINK":["Hot foil + 3D selective varnish", "Pink"],
            "UV3DRV-Rouge":["Hot foil + 3D selective varnish", "Red"],
            "UV3DRV-GOLD MAT":["Hot foil + 3D selective varnish", "Gold matt"],
            "UV3DRV-SILVER MAT":["Hot foil + 3D selective varnish", "Silver matt"],
            "UV3DRV-VERT":["Hot foil + 3D selective varnish", "Green"]
        }
        return trad_special_finish_back_side
    
    # Brochure, finiton complexe sans un pelliculage n'est plus possible
    elif key == "cover_special_finishing":
        trad_cover_special_finishing = {
            "UVR":["2D selective varnish", "None"],
            "UV3DR":["3D selective varnish", "None"]  
        }
        return trad_cover_special_finishing
    
    elif key == "corner":
        trad_corner = {
            "CR":"&Top left corner=Rounded&Top right corner=Rounded&Bottom left corner=Rounded&Bottom right corner=Rounded",
            "CRN":"&Top left corner=Rounded&Top right corner=Rounded&Bottom left corner=Rounded&Bottom right corner=Rounded"
        }
        return trad_corner
    
    elif key == "perfo":
        trad_perfo = {
            "1PERF4" : "1 Hole 4 mm",
            "None" : "None"
        }
        return trad_perfo
    
    # Traduction des types de plis et façonnage
    elif key == "fold":
        trad_folding = {
            "1PC":["4 Sided Half Fold", "Delivered folded", 2.0],
            "2PA":["6 Sided Accordion Fold", "Delivered folded", 3.0],
            "2PR":["6 Sided Roll Fold", "Delivered folded", 3.0],
            "2PF":["6 Sided Gate Fold", "Delivered folded", 2.0],
            "1RC":["4 Sided Half Fold", "Creased and delivered flat", 2.0],
            "2RA":["6 Sided Accordion Fold", "Creased and delivered flat", 3.0],
            "2RR":["6 Sided Roll Fold", "Creased and delivered flat", 3.0],
            "2RF":["6 Sided Gate Fold", "Creased and delivered flat", 2.0],
            "1RC-1PC":["4 Sided Half Fold", "Creased and delivered folded", 2.0],
            "2RA-2PA":["6 Sided Accordion Fold", "Creased and delivered folded", 3.0],
            "2RR-2PR":["6 Sided Roll Fold", "Creased and delivered folded", 3.0],
            "2RF-2PF":["6 Sided Gate Fold", "Creased and delivered folded", 2.0],
            "5PA+2PR":["36 Sided Accordion + Roll Fold", "Delivered folded"]
        }
        return trad_folding
    
    elif key == "decoupe":
        trad_decoupe = {
            "":"Coupe droite vectorielle",
            "DECV":"Une découpe à la forme vectorielle",

        }
        return trad_decoupe
    elif key == "oeillet":
        trad_oeillet = {
            "":"Sans",
            "OEIL":"À chaque angle"
        }
        return trad_oeillet