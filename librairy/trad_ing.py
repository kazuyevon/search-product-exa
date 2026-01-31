# Fonction centrale de traduction pour les références d'origine Boutique (ING).
# Elle assure la correspondance entre les codes boutiques et les labels Exaprint.
def Trad(key):
    # Format des produits (ex: 210X297 -> 21 x 29,7 cm)
    if key == "size":
        trad_size = {
            # Flyer
            "148X210": "14,8 x 21 cm",
            "210X297": "21 x 29,7 cm",
            "210X296": "21 x 29,7 cm",
            "210X300": "21 x 29,7 cm",
            "99X210": "9,9 x 21 cm",
            "100X210": "10 x 21 cm",
            "105X148": "10,5 x 14,8 cm",
            "74X105": "7,4 x 10,5 cm",
            "140X140": "14 x 14 cm",
            "297X420": "29,7 x 42 cm",
            "148X148": "14,8 x 14,8 cm",
            "210X210": "21 x 21 cm",
            "190X1800":"60 x 58,8 cm",
            "150X1800":"60 x 44,8 cm",
            # Flycut
            "100X250":"Door hanger L",
            "67X170":"Door hanger S",
            "150X210":"Car mirror hanger",
            "DIAM140":"Circle",
            # Carte
            "54X85":"8,5 x 5,4 cm",
            "82X128":"8,2 x 12,8 cm",
            "99X210":"9,9 x 21 cm",
            "105X148":"10,5 x 14,8 cm",
            # Dépliant à revoir pour ing
            "21x21": "21 x 21 cm",
            "A2":"42 x 59,4 cm",
            "63x30":"63 x 29,7 cm",
            "45x21":"44,4 x 21 cm",
            "63x21":"63 x 21 cm",
            "42x15":"42 x 14,8 cm",
            "10x15":"60 x 44,8 cm",
            "10x19":"60 x 58,8 cm",
            "35x50":"35 x 50 cm",
            #"Affiche 
            "500X700":"50 x 70 cm",
            "594X841":"A1", # à voir
            "700X1000":"70 x 100 cm",
            "800X1200":"80 x 120 cm",
            "895X1280":"89,5 x 128 cm",
            "1200X1600":"120 x 160 cm",
            "1200x1760":"120 x 176 cm",
            "1600X2400":"240 x 160 cm",
            "2400X3200":"320 x 240 cm", 
            "3000X4000":"400 x 300 cm",
            #Tête de lettre
            "210X297":"21 x 29,7 cm"
            
            
        }
        return trad_size

    if key == "size_br":
        trad_size_br = {
            # Flyer
            "148X210": "A5",
            "210X297": "A4",
            "99X210": "B6",
            "105X148": "A6",
            "148X148": "14.8 x 14.8",
            "210X210": "21 x 21"
        }
        return trad_size_br
    
    if key == "size_roll": # roll-up et banner
        trad_size_roll = {
            # Roll-up
            "840X2040":"84 x 204 cm",
            "1190X2040":"119 x 204 cm",
            "1490X2040":"149 x 204 cm",
            "1200X2100":"120 x 210 cm",
            "990X2040":"99 x 204 cm",
            "820X2040":"82 x 204 cm",
            "1980X2040":"198 x 204 cm",
            "850X2020":"85 x 202 cm",
            "800X2100":"80 x 210 cm",
            "2000X2500":"200 x 250 cm",
            "2000X3000":"200 x 300 cm",
            "785X2000":"78,5 x 200 cm",
            "297X420":"A3",
            "210X297":"A4",
            "600X1600":"60 x 160 cm",
            "700X1800":"70 x 180 cm",
            "800X2000":"80 x 200 cm",
            "600X1600":"60 x 160 cm",
            "800X1900":"80 x 190 cm"
        }
        return trad_size_roll

    elif key == "size_panel":
        trad_size_panel = {
            #Panneau
            "200X300":"20 x 30 cm",
            "300X400":"30 x 40 cm",
            "400X600":"40 x 60 cm",
            "500X700":"50 x 70 cm",
            "600X800":"60 x 80 cm",
            "700X1000":"70 x 100 cm",
            "800X1200":"80 x 120 cm"
        }
        return trad_size_panel

    # Colorimétrie ING (ex: QFRONT -> 4/0 CMYK)
    elif key == "color":
        trad_color = {
            "QFRONT":"4/0 - CMYK",
            "QBOTH":"4/4 - CMYK/CMYK",
            "BLACKFRONT":"1/0 - BLACK",
            "BLACKBOTH":"1/1 - BLACK/BLACK"
        }
        return trad_color
    
    elif key == "impression":
        trad_impression = {
            "QFRONT":"Quadri recto",
            "QBOTH":"Quadri recto verso",
            "QBOTH-SAME_VISUAL":"Quadri recto verso - 2 faces identiques",
            "QBOTH-2DIFF_VISUAL":"Quadri recto verso - 2 faces différentes"
        }
        return trad_impression
    
    # Types de papiers et supports ING
    elif key == "paper":
        trad_paper = {
            "90G-OFF": "Classic Uncoated 90gsm",
            "90G-GLOSS": "Classic gloss 90gsm",
            "135G-GLOSS": "Classic gloss 135gsm",
            "170G-GLOSS": "Classic gloss 170gsm",
            "300G-GLOSS": "Classic gloss 300gsm",
            "135G-SATIN": "Classic demimatt 135gsm",
            "170G-SATIN": "Classic demimatt 170gsm",
            "250G-SATIN": "Classic demimatt 250gsm",
            "350G-SATIN": "Classic demimatt 350gsm",
            "135G-MAT": "Classic demimatt 135gsm",
            "170G-MAT": "Classic demimatt 170gsm",
            "250G-MAT": "Classic demimatt 250gsm",
            "350G-MAT": "Classic demimatt 350gsm",
            "450G-MAT": "Classic demimatt 450gsm",
            "250G-BRISTOL": "Bristol smooth 250gsm",
            "400G-BRISTOL": "Bristol smooth 400gsm",
            "80G-RECYCLED":"White recycled uncoated 80 gsm",
            "115G-RECYCLED_UNBLEACHED":"Unbleached recycled coated smooth 115 gsm",
            "130G-RECYCLED":"White recycled coated smooth 130 gsm",
            "135G-RECYCLED_UNBLEACHED":"Unbleached recycled uncoated smooth 135 gsm", 
            "250G-RECYCLED":"Recycled coated smooth 250gsm", 
            "350G-RECYCLED":"Recycled coated smooth 350gsm",
            "170G-YUPO":"Yupo Tako 170gsm",
            "230G-TEAR_PROOF":"Tear proof 230gsm",
            "450G-TEAR_PROOF":"Tear proof 450gsm",
            "100G-KINGDOM_WHITE":"100 KING",
            # ROll-up
            "270G-POLYESTER_M1":"270g tissu polyester M1",
            # "":"375g bâche blanche PVC dos noir B1",
            # "":"450g bâche frontlit laminée PVC B1",
            # "":"450g bâche blanche PVC dos noir B1",
            "195U-PVC_GREYBACK":"PVC dos gris", # 195µ PVC dos gris
            "375G-PVC_BLACKBACK_M1":"375g bâche blanche PVC dos noir B1",
            "450G-BAN_PVC_M1":"450g bâche frontlit laminée PVC B1",
            "450G-PVC_BLACKBACK_M1":"450g bâche blanche PVC dos noir B1",
            # "JET UP":"",
            # "300 TRANS":"",
            # "200 PP RECY DOS GRIS":"",
            "300G-POLYESTER_BACKBLACK":"300g toile polyester dos noir",
            # "300 BIOTEX":"300g toile sans PVC dos gris M1",
            "260G-POLYESTER_M1":"260g tissu polyester sans PVC M1",
            "280G-COTTON_M1":"280g tissu blanc dos gris M1",
            "280G-POLYESTER_BLACKBACKM1":"280g sans PVC M1 dos gris",
            # "500 EXPO":"",
            "500G-PVC":"500g bâche PVC",
            "510G-PVC":"510g bâche",
            "510G-BAN_PVC_B1":"510g bâche",
            # "JETUP BC":"300g Tissu polyester sans PVC M1"

        }
        return trad_paper
    
    elif key == "paper_br":
        trad_paper_br = {
            "90G-OFF": "Classic Uncoated 90 gsm",
            "90G-GLOSS": "Classic gloss 90 gsm",
            "90G-MAT": "Classic demimatt 90 gsm",
            "90G-SATIN": "Classic demimatt 90 gsm",
            "120G-OFF": "Classic Uncoated 120 gsm",
            "135G-GLOSS": "Classic gloss 135 gsm",
            "170G-GLOSS": "Classic gloss 170 gsm",
            "135G-MAT": "Classic demimatt 135 gsm",
            "170G-MAT": "Classic demimatt 170 gsm",
            "135G-SATIN": "Classic demimatt 135 gsm",
            "170G-SATIN": "Classic demimatt 170 gsm",
            "80G-RECYCLED":"White recycled uncoated 80 gsm",
            "115G-RECYCLED_UNBLEACHED":"Unbleached recycled coated smooth 115 gsm",
            "130G-RECYCLED":"White recycled coated smooth 130 gsm",
            "135G-RECYCLED_UNBLEACHED":"Unbleached recycled uncoated smooth 135 gsm"
        }
        return trad_paper_br
    
    elif key == "paper_aff":
        trad_paper_aff = {
            "90G-OFF": "Classic Uncoated 90g",
            "135G-GLOSS": "Classic gloss 135g",
            "135G-SATIN": "Classic demimatt 135g",
            "135G-MAT": "Classic demimatt 135g",
            "170G-GLOSS": "Classic gloss 170g",
            "170G-SATIN": "Classic demimatt 170g",
            "170G-MAT": "Classic demimatt 170g",
            "150G-MAT": "Classic demimatt 150g",
            "115G-BLUEBACK_AFF":"Blueback REH 120g",
            "120G-BLUEBACK_AFF":"Blueback REH 120g",
            "90G-GREENFLUO_PAPER":"Neon green uncoated 90g",
            "90G-YELLOWFLUO_PAPER":"Neon yellow uncoated 90g",
            "90G-ORANGEFLUO_PAPER":"Neon otange uncoated 90g",
            "115G-RECYCLED_UNBLEACHED":"Unbleached recycled coated smooth 115 g",
            "135G-RECYCLED_UNBLEACHED":"Unbleached recycled uncoated smooth 135 g"
        }
        return trad_paper_aff
    
    elif key == "paper_panneau":
        trad_paper_panneau = {
            "3MM-AKILUX": "Polypropylène alvéolaire 3,5 mm",
            "3.5MM-AKILUX": "Polypropylène alvéolaire 3,5 mm",
            "4MM-AKILUX": "Polypropylène alvéolaire 5 mm",
            "4.5MM-AKILUX": "Polypropylène alvéolaire 5 mm",
            "5MM-AKILUX": "Polypropylène alvéolaire 5 mm",
            "3MM-PP_HONEYCOMB_PANEL":"Polypropylène alvéolaire 3,5 mm",
            "3MM-DIB": "Dibond® 3 mm",
            # "4MM-DIB": "", #Indispo
            "3MM-AKIPRINT":"Akyplac® 3 mm",
            "2MM-PVC_FOAM_RIGID_PANEL_B1":"Forex® 3 mm",
            "3MM-PVC_FOAM_RIGID_PANEL":"Forex® 3 mm",
            "5MM-FOREX":"Forex® 5 mm",
            "5MM-PVC_FOAM_RIGID_PANEL_B1":"Forex® 5 mm",
            # "10MM-FOREX":"", #Indispo
            "555G-WHITE_CARDBOARD":"Carton outdoor",
            "3MM-EXPAND_PVC":"PVC expansé recyclé 3 mm",
            "5MM-EXPAND_PVC":"PVC expansé recyclé 5 mm",
            "5MM-EXPAND_PVC":"PVC expansé recyclé 10 mm",
            "5MM-VISCOM":"Carton plume 5 mm",
            "10MM-VISCOM":"Carton plume 10 mm",
            "5MM-KAPA_PLAST":"Kapa®plast lisse 5 mm",
            "10MM-KAPA_LINE":"Kapa®plast lisse 10 mm",
            "5MM-KAPA_TEX":"Kapa®tex effet toile 5 mm",
            "3MM-PLEXI":"Plexy transparent",
            "10MM-KIBOX":"Kibox 10 mm"
        }
        return trad_paper_panneau

    elif key == "cover_paper":
        trad_paper_cover = {
             "250G-GLOSS":"Classic gloss 250 gsm", 
             "250G-SATN":"Classic demimatt 250 gsm", 
             "250G-MAT":"Classic demimatt 250 gsm", 
             "300G-GLOSS":"Classic Gloss 300 gsm", 
             "300G-SATIN":"Classic Demimatt 300 gsm", 
             "300G-MAT":"Classic Demimatt 300 gsm", 
             "300G-OFF":"Uncoated 300 gsm", 
             "250G-RECYCLED":"Recycled coated smooth 250 gsm", 
             "350G-RECYCLED":"Recycled coated smooth 350 gsm"
        }
        return trad_paper_cover
    
    elif key == "lamination":
        trad_lamination = {
            "COATED-GLOSS-FRONT": "Single sided Gloss",
            "COATED-MAT-FRONT": "Single sided Matt",
            "COATED-SOFTTOUCH-FRONT": "Single sided Soft Touch Matt",
            "COATED-GLOSS-BOTH": "Double sided Gloss",
            "COATED-MAT-BOTH": "Double sided Matt",
            "COATED-SOFTTOUCH-BOTH": "Double sided Soft Touch Matt",
            "UV_SELECT-GLOSS-FRONT": "Sélectif recto",
            "SOFTTOUCHCOAT-FRONT": "Single sided Soft Touch Matt",
            "SOFTTOUCHCOAT-BOTH": "Double sided Soft Touch Matt",
            "NOFINISH-NOEFFECT-NOPAGE":"None",
            "None":"None"
        }
        return trad_lamination
    
    elif key == "pelliculage_panneau":
        trad_pelliculage_panneau = {
            "GLOSS_ANTIUV_ANTITAG_SUPERGLUE": "Ultra brillant recto",
            "UV_GLOSS_FRONT":"Ultra brillant recto",
            "UV_GLOSS_BOTH":"Ultra brillant recto verso",
            "LAM_GLOSS":"Brillant recto",
            "LAM_MAT":"Mat recto",
            # "VELLEDA":"", # Non dispo
            "NOFINISH":"Sans"
        }
        return trad_pelliculage_panneau
    
    elif key == "cover_lamination":
        trad_cover_lamination = {
            "COATED-GLOSS-COVER_OUTER_PAGES": "Gloss",
            "COATED-MAT-COVER_OUTER_PAGES": "Matt",
            "COATED-SOFTTOUCH-COVER_OUTER_PAGES": "Soft Touch"
        }
        return trad_cover_lamination
    
    elif key == "special_finish_recto":
        trad_special_finish_recto = {
            "UV_SELECT-GLOSS-FRONT":["Vernis sélectif 2D", "None"],
            "3D_SELECT-GLOSS-FRONT":["Vernis sélectif 3D", "None"],
            "UV3DRV":["Vernis sélectif 3D", "None"], 
            "HOT_GILDING-SILVER-FRONT":["Dorure à chaud", "Silver gloss"],
            "HOT_GILDING-GOLD-FRONT":["Dorure à chaud", "Gold gloss"],
            "HOT_GILDING-BLUE-FRONT":["Dorure à chaud", "Blue"],
            "HOT_GILDING-COPPER-FRONT":["Dorure à chaud", "Copper"],
            "HOT_GILDING-HOLO-FRONT":["Dorure à chaud", "Holographic"],
            "HOT_GILDING-PINK-FRONT":["Dorure à chaud", "Pink"],
            "HOT_GILDING-RED-FRONT":["Dorure à chaud", "Red"],
            "HOT_GILDING-SILVER_MAT-FRONT":["Dorure à chaud", "Silver mat"],
            "HOT_GILDING-GREEN-FRONT":["Dorure à chaud", "Green"],
            "GLITTER-GOLD-FRONT":["Vernis sélectif paillette", "Gold"],
            "GLITTER-SILVER-FRONT":["Vernis sélectif paillette", "Silver"],
            "COATED-SCRATCH_INK-FRONT":["Encre à gratter", ""],
            
            #Dorure à chaud + vernis sélectif 3D
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-GOLD-FRONT":["Dorure à chaud + vernis sélectif 3D", "Gold gloss"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-SILVER-FRONT":["Dorure à chaud + vernis sélectif 3D", "Silver gloss"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-COPPER-FRONT":["Dorure à chaud + vernis sélectif 3D", "Copper"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-BLUE-FRONT":["Dorure à chaud + vernis sélectif 3D", "Blue"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-HOLO-FRONT":["Dorure à chaud + vernis sélectif 3D", "Holographic"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-PINK-FRONT":["Dorure à chaud + vernis sélectif 3D", "Pink"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-RED-FRONT":["Dorure à chaud + vernis sélectif 3D", "Red"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-SILVER_MAT-FRONT":["Dorure à chaud + vernis sélectif 3D", "Silver matt"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-GREEN-FRONT":["Dorure à chaud + vernis sélectif 3D", "Green"],
            "COATED-SCRATCH_INK-FRONT":["Encre à gratter", "None"],
            "NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3":["", "None"]
        }
        return trad_special_finish_recto
    
    elif key == "special_finish_verso":
        trad_special_finish_verso = {
            "UV_SELECT-GLOSS-BOTH":["Vernis sélectif 2D", "None"],
            "3D_SELECT-GLOSS-BOTH":["Vernis sélectif 3D", "None"],
            "GLITTER-GOLD-BOTH":["Vernis sélectif paillette", "Gold"],
            "GLITTER-SILVER-BOTH":["Vernis sélectif paillette", "Silver"],

            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-GOLD-FRONT":["Dorure à chaud + vernis sélectif 3D", "Gold gloss"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-SILVER-FRONT":["Dorure à chaud + vernis sélectif 3D", "Silver gloss"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-COPPER-FRONT":["Dorure à chaud + vernis sélectif 3D", "Copper"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-BLUE-FRONT":["Dorure à chaud + vernis sélectif 3D", "Blue"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-HOLO-FRONT":["Dorure à chaud + vernis sélectif 3DD", "Holographic"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-PINK-FRONT":["Dorure à chaud + vernis sélectif 3D", "Pink"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-RED-FRONT":["Dorure à chaud + vernis sélectif 3D", "Red"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-SILVER_MAT-FRONT":["Dorure à chaud + vernis sélectif 3D", "Silver matt"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-GREN-FRONT":["Dorure à chaud + vernis sélectif 3D", "Green"],
            "NOFINISH-NOEFFECT-NOPAGE-NOFINISH2-NOEFFECT2-NOPAGE2-NOFINISH3-NOPAGE3":["", "None"],
            "None":["Sans", "None"]
        }
        return trad_special_finish_verso
    # Dépliant
    elif key == "special_finish_front_side":
        trad_special_finish_front_side = {
            "UV_SELECT-GLOSS-FRONT":["2D selective varnish", "None"],
            "3D_SELECT-GLOSS-FRONT":["3D selective varnish", "None"],
            "HOT_GILDING-SILVER-FRONT":["Hot foil", "Silver gloss"],
            "HOT_GILDING-GOLD-FRONT":["Hot foil", "Gold gloss"],
            "HOT_GILDING-BLUE-FRONT":["Hot foil", "Blue"],
            "HOT_GILDING-COPPER-FRONT":["Hot foil", "Copper"],
            "HOT_GILDING-HOLO-FRONT":["Hot foil", "Holographic"],
            "HOT_GILDING-PINK-FRONT":["Hot foil", "Pink"],
            "HOT_GILDING-RED-FRONT":["Hot foil", "Red"],
            "HOT_GILDING-SILVER_MAT-FRONT":["Hot foil", "Silver mat"],
            "HOT_GILDING-GOLD_MAT-FRONT":["Hot foil", "Gold mat"],
            "HOT_GILDING-GREEN-FRONT":["Hot foil", "Green"],
            "GLITTER-GOLD-FRONT":["Selective glitter varnish", "Gold"],
            "GLITTER-SILVER-FRONT":["Selective glitter varnish", "Silver"],
            
            #Dorure à chaud + vernis sélectif 3D
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-GOLD-FRONT":["Hot foil + 3D selective varnish", "Gold gloss"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-SILVER-FRONT":["Hot foil + 3D selective varnish", "Silver gloss"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-COPPER-FRONT":["Hot foil + 3D selective varnish", "Copper"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-BLUE-FRONT":["Hot foil + 3D selective varnish", "Blue"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-HOLO-FRONT":["Hot foil + 3D selective varnish", "Holographic"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-PINK-FRONT":["Hot foil + 3D selective varnish", "Pink"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-RED-FRONT":["Hot foil + 3D selective varnish", "Red"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-SILVER_MAT-FRONT":["Hot foil + 3D selective varnish", "Silver matt"],
            "3D_SELECT-GLOSS-FRONT-HOT_GILDING-GREEN-FRONT":["Hot foil + 3D selective varnish", "Green"]
        }
        return trad_special_finish_front_side
    
    # Dépliant
    elif key == "special_finish_back_side":
        trad_special_finish_back_side = {
            "UV_SELECT-GLOSS-BOTH":["2D selective varnish", "None"],
            "3D_SELECT-GLOSS-BOTH":["3D selective varnish", "None"], 
            "GLITTER-GOLD-FRONT":["Selective glitter varnish", "Gold"],
            "GLITTER-SILVER-FRONT":["Selective glitter varnish", "Silver"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-GOLD-FRONT":["Hot foil + 3D selective varnish", "Gold gloss"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-SILVER-FRONT":["Hot foil + 3D selective varnish", "Silver gloss"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-COPPER-FRONT":["Hot foil + 3D selective varnish", "Copper"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-BLUE-FRONT":["Hot foil + 3D selective varnish", "Blue"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-HOLO-FRONT":["Hot foil + 3D selective varnish", "Holographic"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-PINK-FRONT":["Hot foil + 3D selective varnish", "Pink"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-RED-FRONT":["Hot foil + 3D selective varnish", "Red"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-GOLD_MAT-FRONT":["Hot foil + 3D selective varnish", "Gold matt"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-SILVER_MAT-FRONT":["Hot foil + 3D selective varnish", "Silver matt"],
            "3D_SELECT-GLOSS-BOTH-HOT_GILDING-GREEN-FRONT":["Hot foil + 3D selective varnish", "Green"],
            "None":["None", "None"]
        }
        return trad_special_finish_back_side
    
    # Brochure
    elif key == "cover_special_finishing":
        trad_cover_special_finishing = {
            "UV_SELECT-GLOSS-COVER_FIRST_PAGE":["2D selective varnish", "None"],
            "3D_SELECT-GLOSS-COVER_FIRST_PAGE":["3D selective varnish", "None"]
        }
        return trad_cover_special_finishing
    
    
    elif key == "corner":
        trad_corner = {
            "ROUND":"&Top left corner=Rounded&Top right corner=Rounded&Bottom left corner=Rounded&Bottom right corner=Rounded",
            "SQUARE":""
        }
        return trad_corner
    
    elif key == "perfo":
        trad_perfo = {
            "NOPERFO":"Sans",
            "4PERFO_CORNERS":"À chaque angle",
            "2PERFO_HEAD":"Aux angles supérieurs",
            "None" : "None"
        }
        return trad_perfo
    
    # Façonnage et types de plis ING
    elif key == "fold":
        trad_folding = {
            "4P-SINGLEFOLD-0CREASE-DELIVERED_FOLDED":["4 Sided Half Fold", "Delivered folded", 2.0],
            "6P-ZFOLD-0CREASE-DELIVERED_FOLDED":["6 Sided Accordion Fold", "Delivered folded", 3.0],
            "6P-LETTERFOLD-0CREASE-DELIVERED_FOLDED":["6 Sided Roll Fold", "Delivered folded", 3.0],
            "6P-OPENGATEFOLD-0CREASE-DELIVERED_FOLDED":["6 Sided Gate Fold", "Delivered folded", 2.0],
            "4P-SINGLEFOLD-1CREASE-DELIVERED_PLANO":["4 Sided Half Fold", "Creased and delivered flat", 2.0],
            "6P-ZFOLD-2CREASE-DELIVERED_PLANO":["6 Sided Accordion Fold", "Creased and delivered flat", 3.0],
            "6P-LETTERFOLD-2CREASE-DELIVERED_PLANO":["6 Sided Roll Fold", "Creased and delivered flat", 3.0],
            "6P-OPENGATEFOLD-2CREASE-DELIVERED_PLANO":["6 Sided Gate Fold", "Creased and delivered flat", 2.0],
            "4P-SINGLEFOLD-1CREASE-DELIVERED_FOLDED":["4 Sided Half Fold", "Creased and delivered folded", 2.0],
            "6P-ZFOLD-2CREASE-DELIVERED_FOLDED":["6 Sided Accordion Fold", "Creased and delivered folded", 3.0],
            "6P-LETTERFOLD-2CREASE-DELIVERED_FOLDED":["6 Sided Roll Fold", "Creased and delivered folded", 3.0],
            "6P-OPENGATEFOLD-2CREASE-DELIVERED_FOLDED":["6 Sided Gate Fold", "Creased and delivered folded", 2.0],
            "8P-LETTERFOLD-0CREASE-DELIVERED_FOLDED":["8 Sided Roll Fold", "Delivered folded", 4.0],
            "8P-ZFOLD-0CREASE-DELIVERED_FOLDED":["8 Sided Accordion Fold", "Delivered folded", 4.0],
            "36P-5ZFOLD_2LETTERFOLD-0CREASE-DELIVERED_FOLDED":["36 Sided Accordion + Roll Fold", "Delivered folded"]
        }
        return trad_folding
    
    elif key == "decoupe":
        trad_decoupe = {
            "STRAIGHT":"Coupe droite vectorielle",
            "CUSTOM":"Une découpe à la forme vectorielle",
            "ROUND":"Une découpe à la forme vectorielle",
            "ROUND_CORNERS":"Une découpe à la forme vectorielle",

        }
        return trad_decoupe
    
    elif key == "rainage":
        trad_rainage = {
            "0CREASE_PANEL":"Sans",
            "1CREASE_PANEL":"1 rainage central",
            # "3CREASE_PANEL":"" # Non disponible
        }
        return trad_rainage
    
    elif key == "oeillet":
        trad_oeillet = {
            "NOEYE":"Sans",
            "4EYES_CORNERS":"À chaque angle",
            "2EYES_UPSIDECORNERS":"Aux angles supérieurs"
        }
        return trad_oeillet
