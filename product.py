# Importation des librairies de données et de traduction
from librairy import data
from librairy import data_exa
from librairy import data_ing
from librairy import list_url_family
from librairy import list_objectid_family
from librairy import list_fp_pages
from librairy import trad_exa
from librairy import trad_ing
import colored

# Définition des couleurs pour les messages système
color_white = colored.fg("white")
color_black = colored.fg("black")
color_red = colored.fg("light_red")
color_green = colored.fg("light_green")

class Product:
    """
    Classe centrale gérant la logique métier d'un produit.
    Elle fait le pont entre les références internes (ING ou EXA) et les 
    paramètres techniques requis pour construire l'URL Exaprint.
    """
    def __init__(self, ref, origin):
        """
        Initialise l'objet Product avec sa référence et son origine.
        Charge tous les dictionnaires de traduction nécessaires selon l'origine (EXA ou ING).
        """
        self.ref_exa = ref
        self.origin_product = origin
        self.exa_split = self.ref_exa.split("-")
        self.url_exa = data.Url_exa()
        self.family = ""
        self.error_log = ""

        # Chargement des listes de supports selon l'origine
        if self.origin_product == "exa":
            self.list_paper_family = data_exa.List_paper_family()
            self.list_cover_paper_family = data_exa.List_cover_paper_family()
        elif self.origin_product == "ing":
            self.list_paper_family = data_ing.List_paper_family()
            
        self.list_selection_field_size = data.List_selection_field_size()
        self.list_url_family = {}
        self.list_objectID_family = {}
        self.list_fp_page = {}

        if self.origin_product == "exa":
            self.trad_size = trad_exa.Trad("size")
            self.trad_size_roll = trad_exa.Trad("size_roll")
            self.trad_size_panel = trad_exa.Trad("size_panel")
            self.trad_size_br = trad_exa.Trad("size_br")
            self.trad_color = trad_exa.Trad("color")
            self.trad_impression = trad_exa.Trad("impression") # ROll-up
            self.trad_paper = trad_exa.Trad("paper") #Pour Carte / Flyer / Dépliant / Affiche
            self.trad_paper_br = trad_exa.Trad("paper_br") #Pour brochure
            self.trad_paper_aff = trad_exa.Trad("paper_aff") #Pour brochure
            self.trad_paper_panneau = trad_exa.Trad("paper_panneau") #Pour panneau
            self.trad_fond_panneau = trad_exa.Trad("fond_panneau") #Pour panneau
            self.trad_paper_cover = trad_exa.Trad("cover_paper") #Pour Brochure
            self.trad_lamination = trad_exa.Trad("lamination")
            self.trad_cover_lamination = trad_exa.Trad("cover_lamination") #Pour Brochure
            self.trad_special_finish_recto = trad_exa.Trad("special_finish_recto")
            self.trad_special_finish_verso = trad_exa.Trad("special_finish_verso")
            self.trad_corner = trad_exa.Trad("corner") #Pour Carte
            self.trad_perforation = trad_exa.Trad("perfo") #Pour Carte
            self.trad_special_finish_front_side = trad_exa.Trad("special_finish_front_side")
            self.trad_special_finish_back_side = trad_exa.Trad("special_finish_back_side")
            self.trad_folding = trad_exa.Trad("fold")
            self.trad_decoupe = trad_exa.Trad("decoupe")
            self.trad_rainage = ""
            self.trad_oeillet = trad_exa.Trad("oeillet")
            self.trad_pelliculage_panneau = trad_exa.Trad("pelliculage_panneau")
        
        elif self.origin_product == "ing":
            self.trad_size = trad_ing.Trad("size")
            self.trad_size_roll = trad_ing.Trad("size_roll")
            self.trad_size_br = trad_ing.Trad("size_br")
            self.trad_size_panel = trad_ing.Trad("size_panel")
            self.trad_color = trad_ing.Trad("color")
            self.trad_impression = trad_ing.Trad("impression") # ROll-up
            self.trad_paper = trad_ing.Trad("paper") #Pour Carte / Flyer / Dépliant / Affiche
            self.trad_paper_br = trad_ing.Trad("paper_br") #Pour brochure
            self.trad_paper_aff = trad_ing.Trad("paper_aff") #Pour brochure
            self.trad_paper_panneau = trad_ing.Trad("paper_panneau") #Pour panneau
            self.trad_paper_cover = trad_ing.Trad("cover_paper") #Pour Brochure
            self.trad_lamination = trad_ing.Trad("lamination")
            self.trad_cover_lamination = trad_ing.Trad("cover_lamination") #Pour Brochure
            self.trad_special_finish_recto = trad_ing.Trad("special_finish_recto")
            self.trad_special_finish_verso = trad_ing.Trad("special_finish_verso")
            self.trad_corner = trad_ing.Trad("corner") #Pour Carte
            self.trad_perforation = trad_ing.Trad("perfo") #Pour Carte
            self.trad_special_finish_front_side = trad_ing.Trad("special_finish_front_side")
            self.trad_special_finish_back_side = trad_ing.Trad("special_finish_back_side")
            self.trad_folding = trad_ing.Trad("fold")
            self.trad_decoupe = trad_ing.Trad("decoupe")
            self.trad_rainage = trad_ing.Trad("rainage")
            self.trad_oeillet = trad_ing.Trad("oeillet")
            self.trad_pelliculage_panneau = trad_ing.Trad("pelliculage_panneau")

        self.url_product = ""
        self.objectID = ""
        self.url_family = ""
        self.size = ""
        self.substrate = ""
        self.support = ""
        self.color = ""
        self.impression = ""
        self.element = ""
        self.finition = ""
        self.lamination = ""
        self.finish_special_recto = ""
        self.finish_special_verso = ""
        self.finish_color = ""
        self.folding = ""
        self.decoupe = ""
        self.rainage = ""
        self.oeillet = ""
        self.pelliculage = ""
        self.panel_color = ""
        self.quantite = ""
        
        self.field_objectID = "objectID="
        self.field_orientation = "&Printing+Orientation=" #Pour Carte / Brochure
        self.field_orientation_custom = "&Orientation+Custom=" # Dépliant
        self.field_size = "&Format+Cockpit=" #Pour CCOM mais cherche dans List_selection_field_size() sinon "&Format=""
        self.field_substrate = "&Substrate="
        self.field_produit = "&Produit="
        self.field_element = "&Élément="
        self.field_finition = "&Finition="
        self.field_support = "&Support="
        self.field_printColor = "&PrintColor="
        self.field_impression = "&Impression="
        self.field_lamination = "&Lamination="
        self.field_cut_shape = "&Cut+Shape=" #Pour Carte
        self.field_perforation = "&Perforation=" #Pour Carte
        self.field_orientation_dep = "&Orientation=" #Pour Dépliant
        self.field_nb_volet = "&Nombre+de+volets="
        self.field_folding = "&Folding="
        self.field_finish_color = "&Finish+Color="#Pour Carte
        self.field_number_sides = "&Number+of+sides+-+Cover+not+included=" #Pour Brochure
        self.field_cover = "&Cover=" #Pour Brochure
        self.field_cover_substrate = "&Cover+Substrate=" #Pour Brochure
        self.field_cover_printColor = "&CoverPrintColor=" #Pour Brochure
        self.field_cover_lamination = "&Cover+Lamination=" #Pour Brochure
        self.field_folded_width = "&Folded+Width="
        self.field_folded_height = "&Folded+Height="
        self.field_delivery_option = "&Delivery+Option="
        self.field_finish_special_recto = "&Finitions+speciales+recto=" #Pour Carte
        self.field_finish_special_verso = "&Finitions+speciales+verso=" #Pour Carte
        self.field_finish_special_recto_dep = "&Special+Finishing+-+Front+Side=" #Pour dépliant
        self.field_finish_special_verso_dep = "&Special+Finishing+-+Back+Side=" #Pour dépliant
        self.field_finish_color_dep = "&Finishing+Color="#Pour Dépliant
        self.field_cover_special_finishing = "&Cover+Special+Finishing=" #Pour Brochure
        self.field_decoupe = "&Découpe="
        self.field_rainage = "&Rainage="
        self.field_oeillet = "&Œillet+M1="
        self.field_pelliculage = "&Pelliculage="
        self.field_quantite = "&Quantité+M1="
        self.field_panel_color ="&Couleur="

        self.selection_objectID = ""
        self.selection_size = ""
        self.selection_orientation = ""
        self.selection_substrate = ""
        self.selection_color = ""
        self.selection_produit = ""
        self.selection_support = ""
        self.selection_impression = ""
        self.selection_element = ""
        self.selection_finition = ""
        self.selection_cut_shape = ""
        self.selection_corner = ""  #"From 1 to 4 rounded corners" ou "4 rounded corners"
        self.selection_perforation = ""
        self.selection_lamination = ""
        self.selection_cover = ""
        self.selection_cover_print_color = ""
        self.selection_cover_substrate = ""
        self.selection_cover_lamination = ""
        self.selection_number_sides = ""
        self.selection_finish_special_recto = ""
        self.selection_finish_color = ""
        self.selection_finish_special_verso = ""
        self.selection_cover_special_finishing = ""
        self.selection_nb_volet = ""
        self.selection_folding = ""
        self.selection_orientation_custom = ""
        self.selection_folded_width = ""
        self.selection_folded_height = ""
        self.selection_delivery_option = ""
        self.selection_fp_page = ""
        self.selection_pelliculage = ""
        self.selection_rainage = ""
        self.selection_oeillet = ""
        self.selection_quantite = ""
        self.selection_panel_color = ""

    def ReplaceValues(self, value):
        """
        Nettoie et encode les valeurs pour qu'elles soient compatibles avec une URL.
        Effectue les remplacements d'espaces, apostrophes, slashs et encodage HTTP.
        """
        if type(value) == tuple or value is None:
            value_replaced = value
        else:
            value_replaced = value.replace("+", "%2B")
            # Gestion spécifique des séparateurs décimaux pour les dépliants
            if self.ref_exa.startswith("DEP") or self.ref_exa.startswith("PLI") or self.ref_exa.startswith("FOLDFLY") or self.ref_exa.startswith("FOLDMAP"):
                value_replaced = value_replaced.replace(",", ".")
            else:
                value_replaced = value_replaced.replace(",", "%2C")
            value_replaced = value_replaced.replace("'", "%27")
            value_replaced = value_replaced.replace("/", "%2F")
            value_replaced = value_replaced.replace(" ", "+")
        return value_replaced

    def get_family(self):
        """
        Détermine la famille du produit à partir du préfixe de la référence.
        C'est cette méthode qui permet d'identifier si on traite une carte, 
        un flyer, un panneau, etc.
        """
        if (self.ref_exa.startswith("CCOM") or self.ref_exa.startswith("CPUB")\
            or self.ref_exa.startswith("CCOR") or self.ref_exa.startswith("CPOS"))\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:4] # 4 premiers caractères
        if (self.ref_exa.startswith("BUSICARD") or self.ref_exa.startswith("CARD"))\
            and self.origin_product == "ing":
            self.family = self.exa_split[0] # 1er champs
        elif self.ref_exa.startswith("FLYCUT")\
            and self.origin_product == "exa":
            self.family = self.exa_split[0] # Tous les caractères
        elif (self.ref_exa.startswith("FLY") or self.ref_exa.startswith("DEP")\
            or self.ref_exa.startswith("PLI") or self.ref_exa.startswith("AFF"))\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:3] # 3 premiers caractères
        elif (self.ref_exa.startswith("FOLDFLY") or self.ref_exa.startswith("FOLDMAP") or self.ref_exa.startswith("FLY") or self.ref_exa.startswith("DOOR_HANGER") or self.ref_exa.startswith("RETROCAR_HANGER")) and self.origin_product == "ing":
            self.family = self.exa_split[0] # 1er champs
        elif self.ref_exa.startswith("TDL")\
            and self.origin_product == "exa":
             self.family = self.exa_split[0][:3] # 3 premiers caractères
        elif self.ref_exa.startswith("LETTERHEAD")\
            and self.origin_product == "ing":
             self.family = self.exa_split[0] # 1er champs
        elif self.ref_exa.startswith("ROLL")\
            and self.origin_product == "exa":
             self.family = self.exa_split[0][:4] # 4 premiers caractères
        elif self.ref_exa.startswith("ECOROLL")\
            and self.origin_product == "exa":
            self.family = self.exa_split[0].replace("ECO", "")
            self.family = self.family[:4] # 4 premiers caractères
        elif self.ref_exa.startswith("ROLLUP")\
            and self.origin_product == "ing":
             self.family = self.exa_split[0].replace("UP", "") # 1er champs - UP
        elif (self.ref_exa.startswith("TAMPON") or self.ref_exa.startswith("SCEAU")\
            or self.ref_exa.startswith("ENCREUR") or self.ref_exa.startswith("BOUTEILLE"))\
            and self.origin_product == "exa":
            self.family = self.exa_split[0] + "-" + self.exa_split[1]
        elif (self.ref_exa.startswith("STAMP") or self.ref_exa.startswith("TEXT_PLATE")\
            or self.ref_exa.startswith("INK_PAD_WOOD") or self.ref_exa.startswith("BOTTLE_INK") or self.ref_exa.startswith("REFILL_STAMP"))\
            and self.origin_product == "ing":
            self.family = self.ref_exa # tout
        elif (self.ref_exa.startswith("ENV") or self.ref_exa.startswith("POCH"))\
            and self.origin_product == "exa":
             self.family = "-".join(self.exa_split[:-2]) # sans les 2 derniers segments
        elif self.ref_exa.startswith("ENV")\
            and self.origin_product == "ing":
             self.family = self.ref_exa # tout
        elif self.ref_exa.startswith("AMALGAMBOARD")\
            and self.origin_product == "ing":
            self.family = self.ref_exa # tout
        elif self.ref_exa.startswith("AMAL")\
            and self.origin_product == "exa":
            self.family = "-".join(self.exa_split[:-2]) # sans les 2 derniers segments
        elif self.ref_exa.startswith("CALEN"):
            self.family = self.ref_exa # tout
        elif (self.ref_exa.startswith("BRCAL") or self.ref_exa.startswith("CALSOUP") or self.ref_exa.startswith("CALMUR")\
              or self.ref_exa.startswith("CALCHEV") or self.ref_exa.startswith("CALC") or self.ref_exa.startswith("SSMAIN"))\
            and self.origin_product == "exa":
            self.family = "-".join(self.exa_split[:-2]) # sans les 2 derniers segments
        elif self.ref_exa.startswith("BR") and "WIREO" in self.ref_exa\
            and self.origin_product == "exa":
            self.family = "-".join(self.exa_split[:-2]) # sans les 2 derniers segments
        elif self.ref_exa.startswith("BR")\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:2] # 2 premiers caractères
        elif self.ref_exa.startswith("BRSTAPLE") or self.ref_exa.startswith("PERFECTBIND")\
            and self.origin_product == "ing":
            self.family = self.exa_split[0] # premier champs
        elif (self.ref_exa.startswith("CHA4") or self.ref_exa.startswith("CHA5"))\
            and self.origin_product == "exa":
            self.family = "-".join(self.exa_split[:-2]) # sans les 2 derniers segments
        elif self.ref_exa.startswith("PRESFOLDER") or self.ref_exa.startswith("BRSPIR")\
            and self.origin_product == "ing":
            self.family = self.ref_exa # tout
        elif (self.ref_exa.startswith("XBAN") or self.ref_exa.startswith("LBAN"))\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:4] # 4 premiers caractères
        elif self.ref_exa.startswith("BANNER")\
            and self.origin_product == "ing":
            self.family = self.exa_split[0] # premier champs
        elif (self.ref_exa.startswith("PANEL") or self.ref_exa.startswith("BUILDING_BOARD"))\
            and self.origin_product == "ing":
            self.family = self.exa_split[0] # premier champs
        elif (self.ref_exa.startswith("PAN") or self.ref_exa.startswith("PVC"))\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:3] # on garde les 3 premiers caractères
        elif self.ref_exa.startswith("PLAQAC")\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:6] # on garde les 6 premiers caractères
        elif self.ref_exa.startswith("PLAQAKI")\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:7] # on garde les 6 premiers caractères
        elif self.ref_exa.startswith("PLAQPLEX")\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:8] # on garde les 8 premiers caractères
        elif self.ref_exa.startswith("PLAQALUDIB")\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:10] # on garde les 10 premiers caractères
        elif self.ref_exa.startswith("PLAQ")\
            and self.origin_product == "exa":
            self.family = self.exa_split[0][:4] # on garde les 4 premiers caractères
        elif self.ref_exa.startswith("POSTER")\
            and self.origin_product == "ing":
            self.family = self.exa_split[0] # on garde le 1er champs

        if self.family != "":
            return self.family
        else:
            self.error_log = f"{color_red}Erreur : Produit ou origine (exa ou ing) non reconnu{color_black}\n"
            return self.error_log
    
    def get_ref_exa(self):
        return self.ref_exa
    
    def get_len_ref_exa(self):
        return len(self.exa_split)

    def get_ref_exa_split(self):
        return self.exa_split
    
    def get_ref_exa_first_element(self):
        return self.exa_split[0]
    
    def get_origin_product(self):
        return self.origin_product
    
    def set_origin_product(self, origin):
        self.origin_product = origin

    def get_ref_exa_paper(self): # "\" pour écrire sur plusieurs lignes"
        
        if self.ref_exa.startswith("BR"):
            return self.exa_split[2]
        elif self.ref_exa.startswith("ROLLUP"):
            return self.exa_split[3:5]
        elif self.ref_exa.startswith("BUSICARD") or self.ref_exa.startswith("CARD") or self.ref_exa.startswith("BANNER"):
            return "-".join(self.exa_split[2:4])
        elif self.ref_exa.startswith("FOLDFLY") or self.ref_exa.startswith("FOLDMAP"):
            return "-".join(self.exa_split[2:4])
        elif (self.ref_exa.startswith("FLY") or self.ref_exa.startswith("DOOR_HANGER") or self.ref_exa.startswith("RETROCAR_HANGER")) and self.origin_product == "ing":
            return "-".join(self.exa_split[2:4])
        elif self.ref_exa.startswith("CCOM") or self.ref_exa.startswith("CPUB")\
        or self.ref_exa.startswith("CCOR") or self.ref_exa.startswith("CPOS")\
        or (self.ref_exa.startswith("FLY") and self.origin_product == "exa") or self.ref_exa.startswith("DEP")\
        or self.ref_exa.startswith("PLI") or self.ref_exa.startswith("AFF")\
        or self.ref_exa.startswith("ROLL") or self.ref_exa.startswith("ECOROLL")\
        or self.ref_exa.startswith("XBAN") or self.ref_exa.startswith("LBAN"):
            return self.exa_split[1]
        
    def get_ref_exa_is_corner(self):
        if ("-CR-" in self.ref_exa and self.origin_product == "exa") or ("-ROUND-" in self.ref_exa and self.origin_product == "ing"):
            return True
        else:
            False
    
    def get_ref_exa_is_perforation(self):
        if "-1PERF4-" in self.ref_exa:
            return True
        else:
            False

    def set_url_product(self, url_product_list):
        self.url_product = url_product_list

    def get_url_product(self):
        return self.url_product

    def set_objectID(self, objectID):
        try:
            self.objectID = self.get_list_objectID_family(objectID)
        except Exception as e:
            self.error_log += f"{color_red}Erreur lors de la définition de l'objectID{color_black}\n"
            return self.error_log

    def get_objectID(self):
        return self.objectID
    
    # --- ACCESSEURS TECHNIQUES (GETTERS & SETTERS) ---
    # Ces méthodes permettent de manipuler les propriétés du produit (papier, format, couleur, etc.)
    # avant leur transformation en paramètres d'URL.

    def set_size(self, size):
        self.size = size
    
    def get_size(self): 
        return self.size
    
    def set_substrate(self, paper): 
        self.substrate = paper

    def get_substrate(self):
        return self.substrate
    
    def set_color(self, color):
        self.color = color

    def get_color(self):
        return self.color
    
    def set_support(self, support): 
        self.support = support

    def get_support(self):
        return self.support
    
    def set_impression(self, impression):
        self.impression = impression

    def get_impression(self):
        return self.impression
    
    def set_element(self, element):
        self.element = element

    def get_element(self):
        return self.element
    
    def set_finition(self, finition):
        self.finition = finition

    def get_finition(self):
        return self.finition
    
    def set_folding(self, fold):
        self.folding = fold

    def get_folding(self):
        return self.folding
    
    def set_url_family(self, url_family):
        try:
            self.url_family = self.get_list_url_family(url_family)
        except Exception as e:
            self.error_log += f"{color_red}Erreur lors de la recherche de l'URL de la famille{color_black}\n"
            return self.error_log

    def get_url_family(self):
        return self.url_family

    def get_url_exa(self):
        return self.url_exa
    
    def get_error_log(self):
        return self.error_log
    
    def add_error_log(self, error):
        self.error_log += error

    def set_lamination(self, lamination):
         self.lamination = lamination

    def set_finish_special_recto(self, special_finish_recto):
         self.finish_special_recto = special_finish_recto

    def set_finish_special_verso(self, special_finish_verso):
         self.finish_special_verso = special_finish_verso

    def set_finish_color(self, finish_color):
         self.finish_color = finish_color

    def set_decoupe(self, decoupe):
        self.decoupe = decoupe
    
    def set_rainage(self, rainage):
        self.rainage = rainage
    
    def set_oeillet(self, oeillet):
        self.oeillet = oeillet

    def set_pelliculage(self, pelliculage):
        self.pelliculage = pelliculage

    def set_quantite(self, quantite):
        self.quantite = quantite

    def set_panel_color(self, color):
        self.panel_color = color

    def get_decoupe(self):
        return self.decoupe
    
    def get_rainage(self):
        return self.rainage
    
    def get_oeillet(self):
        return self.oeillet
    
    def get_pelliculage(self):
        return self.pelliculage
    
    def get_quantite(self):
        return self.quantite

    def get_panel_color(self):
        return self.panel_color

    # List
    def get_list_paper_family(self, family):
        return self.list_paper_family[family]
    
    def get_list_cover_paper_family(self, family):
        return self.list_cover_paper_family[family]
    
    def get_list_url_family(self, family):
        self.list_url_family = list_url_family.List_url_family()
        return self.list_url_family[family]
    
    def get_list_objectID_family(self, family):
        self.list_objectID_family = list_objectid_family.List_objectID_family()
        return self.list_objectID_family[family]
    
    def get_list_selection_field_size(self, family):
        self.field_size = self.list_selection_field_size[family]
        self.field_produit = self.list_selection_field_size[family]
        return self.list_selection_field_size[family]
    
    def get_list_fp_page(self, family, deadline=""): # "\" pour écrire sur plusieurs lignes"
        if self.ref_exa.startswith("TAMPON") or self.ref_exa.startswith("SCEAU") or self.ref_exa.startswith("ENCREUR")\
            or self.ref_exa.startswith("BOUTEILLE") or self.ref_exa.startswith("PLAQUE") or self.ref_exa.startswith("ENV")\
            or self.ref_exa.startswith("POCH") or self.ref_exa.startswith("BRCAL") or self.ref_exa.startswith("CALSOUP")\
            or self.ref_exa.startswith("CALMUR") or self.ref_exa.startswith("CALCHEV") or self.ref_exa.startswith("CALC")\
            or self.ref_exa.startswith("AMAL") or self.ref_exa.startswith("AMALGAMBOARD")\
            or self.ref_exa.startswith("CHA4") or self.ref_exa.startswith("CHA5") or self.ref_exa.startswith("PRESFOLDER")\
            or self.ref_exa.startswith("PLAQ") or self.ref_exa.startswith("TDL") or self.ref_exa.startswith("LETTERHEAD")\
            or self.ref_exa.startswith("STAMP") or self.ref_exa.startswith("TEXT_PLATE") \
            or self.ref_exa.startswith("INK_PAD_WOOD") or self.ref_exa.startswith("BOTTLE_INK") or self.ref_exa.startswith("REFILL_STAMP")\
            or (self.ref_exa.startswith("BR") and "WIREO" in self.ref_exa) or self.ref_exa.startswith("BRSPIR"):
            try:
                self.list_fp_page = list_fp_pages.List_FP_page()
                fp_page = self.list_fp_page[str(family)]
                return fp_page
            except KeyError as e:
                self.error_log += f"{color_red}Erreur lors de la recherche de fp_pages{color_black}\n"
                return self.error_log
        else:
            try:
                fp_page =  self.list_fp_page[str(family) + "-" + deadline]
                self.list_fp_page = []
                return fp_page
            except KeyError as e:
                self.error_log += f"{color_red}Erreur lors de la recherche de fp_pages{color_black}\n"
                return self.error_log

    # --- MÉTHODES DE TRADUCTION ---
    # Ces méthodes interrogent les dictionnaires chargés à l'initialisation
    # pour convertir un code de référence en désignation textuelle Exaprint.

    def get_trad_size(self, size=""):
        """Traduit le format (A4, A5, etc.)"""
        try:
            return self.trad_size[size]
        except KeyError as e:
            self.error_log += f"{color_red}Erreur de traduction de dimensions: {e}{color_black}\n"
            return self.error_log
    
    def get_trad_size_br(self, size):
        """Traduit le format spécifique aux brochures"""
        try:
            return self.trad_size_br[size]
        except KeyError as e:
            self.error_log += f"{color_red}Erreur de traduction de dimensions: {e}{color_black}\n"
            return self.error_log

    def get_trad_size_roll(self, size):
        """Traduit le format pour les Roll-ups"""
        return self.trad_size_roll[size]
    
    def get_trad_size_panel(self, size="", dim=""):
        """Traduit le format des panneaux ou calcule les dimensions sur mesure"""
        try:
            return self.trad_size_panel[size]
        except KeyError:
            # Conversion brute des dimensions si le format standard n'est pas trouvé
            if self.origin_product == "exa":
                largeur = str(float(dim.split("x")[0]))
                hauteur = str(float(dim.split("x")[1]))
            elif self.origin_product == "ing":
                largeur = str(float(dim.split("X")[0])/10)
                hauteur = str(float(dim.split("X")[1])/10)
            return largeur, hauteur

    def get_trad_color(self, color):
        """Traduit la colorimétrie (ex: 4/0, 4/4)"""
        return self.trad_color[color]
    
    def get_trad_paper(self, paper):
        """Traduit le type de papier standard"""
        return self.trad_paper[paper]
    
    def get_trad_paper_br(self, paper):
        """Traduit le papier spécifique aux brochures (Pages intérieures)"""
        return self.trad_paper_br[paper]
    
    def get_trad_paper_aff(self, paper):
        """Traduit le papier spécifique aux affiches"""
        return self.trad_paper_aff[paper]

    def get_trad_paper_panneau(self, paper):
        """Traduit le support pour les panneaux rigides"""
        return self.trad_paper_panneau[paper]
    
    def get_trad_paper_cover(self, paper_cover):
        """Traduit le papier spécifique à la couverture des brochures"""
        return self.trad_paper_cover[paper_cover]
    
    def get_trad_lamination(self, lamination):
        """Traduit le type de pelliculage/lamination"""
        return self.trad_lamination[lamination]
    
    def get_trad_pelliculage_panneau(self, pelliculage):
        """Traduit le pelliculage spécifique aux panneaux"""
        return self.trad_pelliculage_panneau[pelliculage]
    
    def get_trad_folding(self, fold):
        """Traduit le type de pliage"""
        return self.trad_folding[fold]

    # --- ACCESSEURS DE CHAMPS TECHNIQUES ---
    # Ces méthodes retournent le nom du paramètre URL utilisé par Exaprint.

    def get_field_objectID(self):
        return self.field_objectID
    
    def get_field_orientation(self):
        return self.field_orientation

    def get_field_orientation_custom(self):
        return self.field_orientation_custom

    # --- GÉNÉRATION DES SEGMENTS DE SÉLECTION D'URL ---
    # Ces méthodes concatènent le nom du champ Exaprint (ex: &Printing+Orientation=)
    # avec la valeur traduite et nettoyée pour former un morceau de l'URL finale.

    def set_selection_objectID(self):
        """Définit le paramètre objectID (identifiant technique de la fiche produit)"""
        self.selection_objectID = self.field_objectID + self.objectID

    def set_selection_size(self):
        """Prépare le paramètre de format dans l'URL (ex: &Format=A4)"""
        if type(self.size) != tuple and self.size is not None:
            self.selection_size = self.field_size + self.ReplaceValues(self.size)
        else:
            self.error_log += f"{color_red}Erreur : Format non valide (tuple ou None){color_black}\n"
            return self.error_log

    def set_selection_substrate(self):
        """Prépare le paramètre du support papier selon la famille de produit"""
        if self.ref_exa.startswith("AFF") or self.ref_exa.startswith("POSTER"):
            self.selection_substrate = self.field_substrate + self.ReplaceValues(self.trad_paper_aff[self.substrate])
        elif (self.ref_exa.startswith("BR") and "PIQ" in self.ref_exa) or self.ref_exa.startswith("BRSTAPLE") or self.ref_exa.startswith("PERFECTBIND"):
            self.selection_substrate = self.field_substrate + self.ReplaceValues(self.trad_paper_br[self.substrate])
        else:
            self.selection_substrate = self.field_substrate + self.ReplaceValues(self.trad_paper[self.substrate])
            
    def set_selection_produit(self):
        """Définit le libellé du produit (Roll-up, Banner, etc.) incluant son format"""
        if "ROLL" in self.ref_exa:
            if "ECO" in self.ref_exa or "DISCOUNT" in self.ref_exa:
                produit = "EcoRoll'up alu " + self.size
            elif " HT " in self.ref_exa or "PREMIUM" in self.ref_exa:
                produit = "Roll'up haut de gamme " + self.size
            elif "A3" in self.ref_exa or "A4" in self.ref_exa or "MINI" in self.ref_exa:
                produit = "Mini roll'up " + self.size
            elif "EXT" in self.ref_exa or "OUTDOOR" in self.ref_exa:
                produit = "Roll'up extérieur " + self.size
            elif "DBLE" in self.ref_exa or "DOUBLE" in self.ref_exa:
                produit = "Roll'up double face " + self.size
            elif "EVOL" in self.ref_exa or "2ROLLS" in self.ref_exa or "DESIGN" in self.ref_exa:
                produit = "Roll'up Design " + self.size
            elif "CARTON" in self.ref_exa or "CARDBOARD" in self.ref_exa:
                produit = "Roll'up carton " + self.size
            else:
                produit = "Roll'up alu " + self.size
        
        if "XBAN" in self.ref_exa or "LBAN" in self.ref_exa or "BANNER" in self.ref_exa:
            if "EXT" in self.ref_exa or "500G-PVC" in self.ref_exa:
                produit = "X-banner extérieur " + self.size
            elif "XBAN" in self.ref_exa or "BANNER_X" in self.ref_exa:
                produit = "X-banner " + self.size
            elif "LBAN" in self.ref_exa or "BANNER_L" in self.ref_exa:
                produit = "L-banner " + self.size
        
        self.selection_produit = self.field_produit + self.ReplaceValues(produit)
        
    def set_selection_orientation(self, orientaion):
        """Définit l'orientation de l'impression (Portrait/Paysage)"""
        if "DEP" in self.ref_exa or "FOLDFLY" in self.ref_exa:
            self.selection_orientation = self.field_orientation_dep + self.ReplaceValues(orientaion)
        else:
            self.selection_orientation = self.field_orientation + self.ReplaceValues(orientaion)

    def set_selection_support(self):
        """Prépare le paramètre du support selon le type de produit (Souple ou Rigide)"""
        if "ROLL" in self.ref_exa or "XBAN" in self.ref_exa or "LBAN" in self.ref_exa or "BANNER" in self.ref_exa:
            self.selection_support = self.field_support + self.ReplaceValues(self.trad_paper[self.support])
        elif "PAN" in self.ref_exa or "PVC" in self.ref_exa or "BUILDING_BOARD" in self.ref_exa or "PLAQ" in self.ref_exa:
            self.selection_support = self.field_support + self.ReplaceValues(self.trad_paper_panneau[self.support])
        else:
            self.selection_support = self.field_support + self.ReplaceValues(self.trad_paper[self.support])

    def set_selection_color(self):
        """Prépare le paramètre de colorimétrie (ex: &PrintColor=4%2B0)"""
        self.selection_color = self.field_printColor + self.ReplaceValues(self.trad_color[self.color])

    def set_selection_impression(self):
        """Définit le type d'impression (ex: Visuels identiques)"""
        self.selection_impression = self.field_impression + self.ReplaceValues(self.trad_impression[self.impression])

    def set_selection_element(self):
        """Définit l'élément commandé (ex: Structure + visuel)"""
        self.selection_element = self.field_element + self.ReplaceValues(self.element)

    def set_selection_finition(self):
        """Définit la finition technique (découpe, coins ronds, etc.)"""
        self.selection_finition = self.field_finition + self.ReplaceValues(self.finition)
    
    def set_selection_cut_shape(self, cut_shape="None"): 
        """Définit la forme de découpe"""
        self.selection_cut_shape = self.field_cut_shape + self.ReplaceValues(cut_shape)

    def set_selection_corner(self, selection_corner): 
        """Définit la gestion des coins arrondis"""
        self.selection_corner = self.ReplaceValues(self.get_trad_corner(selection_corner))

    def unset_selection_corner(self):
        """Supprime la sélection des coins arrondis"""
        self.selection_corner = ""

    def set_selection_perforation(self, field_perforation="&Perforation=", perforation=""): 
        """Définit les perforations (trous de classeur, etc.)"""
        self.field_perforation = field_perforation
        self.selection_perforation = self.field_perforation + self.ReplaceValues(self.get_trad_perforation(perforation))

    def set_selection_lamination(self, field_lamination="&Lamination="):
        """Définit le type de pelliculage (Mat, Brillant, Soft Touch)"""
        self.field_lamination = field_lamination
        self.selection_lamination = self.field_lamination + self.ReplaceValues(self.trad_lamination[self.lamination])

    def set_selection_cover(self, cover): 
        """Définit si une couverture est ajoutée au document"""
        self.selection_cover = self.field_cover + self.ReplaceValues(cover)

    def set_selection_cover_print_color(self, cover_color):
        """Définit la colorimétrie de la couverture"""
        self.selection_cover_print_color = self.field_cover_printColor + self.ReplaceValues(self.trad_color[cover_color])

    def set_selection_cover_substrate(self, cover_paper):
        """Définit le papier de la couverture"""
        self.selection_cover_substrate = self.field_cover_substrate + self.ReplaceValues(self.trad_paper_cover[cover_paper])

    def set_selection_cover_lamination(self, cover_lamination):
        """Définit le pelliculage de la couverture"""
        try:
            self.selection_cover_lamination = self.field_cover_lamination + self.ReplaceValues(self.trad_cover_lamination[cover_lamination])
        except KeyError as e:
            self.error_log += f"{color_red}La finition couverture est introuvable {e}{color_black}\n"
            return self.error_log 

    def set_selection_number_sides(self): 
        """Définit le nombre de pages intérieures (sans la couverture)"""
        if self.origin_product == "exa":
            self.selection_number_sides = self.field_number_sides + self.exa_split[1].replace(" ", "").replace("p", "")
        if self.origin_product == "ing":
            self.selection_number_sides = self.field_number_sides + self.exa_split[6].replace("P", "")

    def set_selection_finish_special_recto(self):
        """Gère les finitions spéciales au recto (Vernis, Dorure, etc.)"""
        try:
            if self.ref_exa.startswith("DEP") or self.ref_exa.startswith("FOLD"):
                self.selection_finish_special_recto = self.field_finish_special_recto_dep + self.ReplaceValues(self.trad_special_finish_front_side[self.finish_special_recto][0])
            else:
                self.selection_finish_special_recto = self.field_finish_special_recto + self.ReplaceValues(self.trad_special_finish_recto[self.finish_special_recto][0])
        except KeyError:
            if self.ref_exa.startswith("DEP") or self.ref_exa.startswith("FOLD"):
                self.selection_finish_special_recto = self.field_finish_special_recto_dep + self.ReplaceValues(self.trad_special_finish_front_side[self.finish_special_recto][0])
            else:
                self.selection_finish_special_recto = self.field_finish_special_recto + self.ReplaceValues(self.trad_special_finish_verso[self.finish_special_recto][0])
    
    def set_selection_finish_color(self, field_finish_color="&Finish+Color="):
        """Définit la couleur de la finition spéciale (ex: Or, Argent)"""
        self.field_finish_color =  field_finish_color
        try:
            if self.ref_exa.startswith("DEP") or self.ref_exa.startswith("FOLD"):
                self.selection_finish_color = self.field_finish_color_dep + self.ReplaceValues(self.trad_special_finish_recto[self.finish_color][1])
            else:
                self.selection_finish_color = self.field_finish_color + self.ReplaceValues(self.trad_special_finish_recto[self.finish_color][1])
        except KeyError:
            if self.ref_exa.startswith("DEP") or self.ref_exa.startswith("FOLD"):
                self.selection_finish_color = self.field_finish_color_dep  + self.ReplaceValues(self.trad_special_finish_verso[self.finish_color][1])
            else:
                self.selection_finish_color = self.field_finish_color  + self.ReplaceValues(self.trad_special_finish_verso[self.finish_color][1])

    def set_selection_finish_special_verso(self):
        """Gère les finitions spéciales au verso"""
        if self.ref_exa.startswith("DEP") or self.ref_exa.startswith("FOLD"):
            self.selection_finish_special_verso = self.field_finish_special_verso_dep + self.ReplaceValues(self.trad_special_finish_back_side[self.finish_special_verso][0])
        else:
            self.selection_finish_special_verso = self.field_finish_special_verso + self.ReplaceValues(self.trad_special_finish_verso[self.finish_special_verso][0])

    def set_selection_cover_special_finishing(self, cover_special_finish): 
        """Définit les finitions spéciales de la couverture"""
        self.selection_cover_special_finishing = self.field_cover_special_finishing + self.ReplaceValues(cover_special_finish)

    def set_selection_nb_volet(self, number_volet, origin):
        """Définit le nombre de volets (ex: 2 volets, 3 volets)"""
        if number_volet == "Autres" or number_volet == "None":
            self.selection_nb_volet = self.field_nb_volet + number_volet
        else:
            self.selection_nb_volet = self.field_nb_volet + str(int(self.trad_folding[number_volet][2])) + "+volets"

    def set_selection_folding(self, folding=""):
        """Définit le type de pliage"""
        if folding != "":
            self.folding = folding
            self.selection_folding = self.field_folding + self.ReplaceValues(self.folding)
        else:
            self.selection_folding = self.field_folding + self.ReplaceValues(self.trad_folding[self.folding][0])

    def set_selection_orientation_custom(self, orientation_custom): 
        """Définit l'orientation personnalisée"""
        self.selection_orientation_custom = self.field_orientation_custom + self.ReplaceValues(orientation_custom)

    def set_selection_folded_width(self, fold_width,):
        """Définit la largeur fermée"""
        self.selection_folded_width = self.field_folded_width + self.ReplaceValues(fold_width)

    def set_selection_folded_height(self, fold_height):
        """Définit la hauteur fermée"""
        self.selection_folded_height = self.field_folded_height + self.ReplaceValues(fold_height)

    def set_selection_delivery_option(self, delivery_option):
        self.selection_delivery_option = self.field_delivery_option + self.ReplaceValues(self.trad_folding[delivery_option][1])

    def set_selection_fp_page(self, fp_page):
        self.selection_fp_page = fp_page

    def set_selection_decoupe(self):
        """Définit le type de découpe pour les panneaux"""
        self.selection_decoupe = self.field_decoupe + self.ReplaceValues(self.trad_decoupe[self.decoupe])
    
    def set_selection_oeillet(self):
        """Définit la présence d'œillets"""
        self.selection_oeillet = self.field_oeillet + self.ReplaceValues(self.trad_oeillet[self.oeillet])
    
    def set_selection_rainage(self):
        """Définit le rainage"""
        self.selection_rainage = self.field_rainage + self.ReplaceValues(self.trad_rainage[self.rainage])

    def set_selection_pelliculage(self):
        """Définit le pelliculage spécifique aux panneaux rigides"""
        self.selection_pelliculage = self.field_pelliculage + self.ReplaceValues(self.trad_pelliculage_panneau[self.pelliculage])

    def set_selection_quantite(self):
        """Définit la quantité"""
        self.selection_quantite = self.field_quantite + self.ReplaceValues(self.quantite)
    
    def set_selection_panel_color(self):
        """Définit la couleur du support rigide (ex: Blanc)"""
        self.selection_panel_color = self.field_panel_color + self.panel_color

    # --- ACCESSEURS DES SÉLECTIONS (GETTERS) ---
    # Ces méthodes retournent les segments d'URL complets pour l'assemblage final.

    def get_selection_objectID(self):
        return self.selection_objectID

    def get_selection_size(self):
        return self.selection_size
            
    def get_selection_support(self):
        return self.selection_support

    def get_selection_orientation(self):
        return self.selection_orientation
            
    def get_selection_substrate(self):
        return self.selection_substrate
            
    def get_selection_color(self):
        return self.selection_color
    
    def get_selection_impression(self):
        return self.selection_impression

    def get_selection_produit(self):
        return self.selection_produit
    
    def get_selection_element(self):
        return self.selection_element
    
    def get_selection_finition(self):
        return self.selection_finition

    def get_selection_cut_shape(self):
        return self.selection_cut_shape

    def get_selection_corner(self):
        return self.selection_corner
            
    def get_selection_perforation(self):
        return self.selection_perforation
            
    def get_selection_lamination(self):
        return self.selection_lamination

    def get_selection_cover(self):
        return self.selection_cover

    def get_selection_cover_print_color(self):
        return self.selection_cover_print_color

    def get_selection_cover_substrate(self):
        return self.selection_cover_substrate
            
    def get_selection_cover_lamination(self):
        return self.selection_cover_lamination
            
    def get_selection_number_sides(self):
        return self.selection_number_sides
            
    def get_selection_finish_special_recto(self):
        return self.selection_finish_special_recto
            
    def get_selection_finish_color(self):
        return self.selection_finish_color

    def get_selection_finish_special_verso(self):
        return self.selection_finish_special_verso

    def get_selection_cover_special_finishing(self):
        return self.selection_cover_special_finishing

    def get_selection_nb_volet(self):
        return self.selection_nb_volet

    def get_selection_folding(self):
        return self.selection_folding

    def get_selection_orientation_custom(self):
        return self.selection_orientation_custom
            
    def get_selection_folded_width(self):
        return self.selection_folded_width
            
    def get_selection_folded_height(self):
        return self.selection_folded_height

    def get_selection_delivery_option(self):
        return self.selection_delivery_option
    
    def get_selection_fp_page(self):
        return self.selection_fp_page
    
    def get_selection_decoupe(self):
        return self.selection_decoupe
    
    def get_selection_rainage(self):
        return self.selection_rainage
    
    def get_selection_oeillet(self):
        return self.selection_oeillet
    
    def get_selection_pelliculage(self):
        return self.selection_pelliculage
    
    def get_selection_quantite(self):
        return self.selection_quantite
    
    def get_selection_panel_color(self):
        return self.selection_panel_color
