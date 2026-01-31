from product import Product

# Fonction de traitement pour les produits de type "Calendrier"
def Calendrier(ref, origin):
    """
    Gère les différents modèles de calendriers (muraux, chevalets, souples, blocs-notes).
    Comme pour les amalgames, la configuration technique est centralisée 
    via la méthode get_list_fp_page de la classe Product.
    """
    product = Product(ref, origin)
    len_normal = 4
    family = product.get_family()
  
    # Traitement commun pour les origines EXA et ING
    if product.get_origin_product() == "exa" or product.get_origin_product() == "ing":
        product.set_url_family(family)
        product.set_objectID(family)
        product.set_selection_objectID()
        
        # Récupération de la configuration complexe (page de sélection technique)
        product.set_selection_fp_page(product.get_list_fp_page(family, ""))

        # Validation de la configuration
        if product.get_url_family() == ""\
            or product.get_selection_fp_page() is None:
            return None, None, product.get_error_log()
        
        # Construction de l'URL finale avec les paramètres de sélection technique
        product.set_url_product(
            product.get_url_exa() + product.get_url_family() + "?"
            + product.get_selection_objectID()
            + "#" 
            + product.get_selection_fp_page()
            )

        return product.get_url_product(), None
   
    

# ref_exa = "BRCALA4-12p-135 CB-QRV-TB-1PERF4 CO-PIQ-GC-+ 4p-300 CB-QRV-TB-PBR-NUM-J6"
# ref_exa = "BRCALA5-28p-135 CB-QRV-TB-1PERF4 CO-PIQ-GC-+ 4p-300 CB-QRV-TB-PBR-NUM-J6"
# ref_exa = "BRCALA5-28p-135 CB-QRV-TB-1PERF4 CO-PIQ-GC-+ 4p-300 CB-QRV-TT-PBR-NUM-J6"
# ref_exa = "BRCALA5-28p-135 CB-QRV-TB-1PERF4 CO-PIQ-GC-TB-NUM-J4"
# ref_exa = "BRCALA5-28p-135 CB-QRV-TB-PIQ-GC-TB-NUM-J4"
# ref_exa = "BRCALA5-28p-135 CB-QRV-TB-1PERF4 CO-PIQ-GC-TT-NUM-J4"
# ref_exa = "BRCAL24x32-16p-170 CB-QRV-TB-1PERF4 CO-PIQ-GC-TB-OFF-J7"
# ref_exa = "CALCHEV30x10-200 CB-QRV-WIR O-GC-12 F-METAL BLC-NUM-J6"
# ref_exa = "CALMUR30x30-200 CB-QRV-WIR O CRO-PC-13 F-METAL N-NUM-J6"
# ref_exa = "CALSOUP8,5x5,4-350 CM-PMR-QR-NUM-J6"
# ref_exa = "CALSOUPA5-350 CM-PMR-QR-NUM-J6"
# ref_exa = "CALCA5-CC18 150CB-QRV-OFF-J10"
# ref_exa = "CALC40x53-CC18 150CB-QRV-OFF-J10"
# ref_exa = "CALC40x53-CC18 150CB-QRV-1 PERF+-OFF-J10"
# ref_exa = "CALEN_YEAR-148X210-350G-MAT-LAND-2P-QBOTH-NOPERFO-COATED-MAT-FRONT"
# ref_exa = "CALEN_YEAR-210X297-350G-MAT-LAND-1P-QFRONT-NOPERFO-NOFINISH-NOEFFECT-NOPAGE"
# ref_exa = "CALEN_LAMINATE-400X530-1.8MM-PAPER_LAMINATE-LAND-2P-QBOTH-PERFO_HEAD"
# ref_exa = "CALEN_WALL_HEADTOTAIL-240X320-170G-GLOSS-LAND-QBOTH-24P-NOCOVER-NOCOVER-NOCOVER-NOCOVER-NOCOVER-STAPLE-0CREASE-COVER_NOFINISH-COVER_NOEFFECT-NOPAGE_COVER-PERFO_OPPOSITE"
# ref_exa = "CALEN_WALL-240X320-170G-GLOSS-LAND-QBOTH-16P-NOCOVER-NOCOVER-NOCOVER-NOCOVER-NOCOVER-STAPLE-0CREASE-COVER_NOFINISH-COVER_NOEFFECT-NOPAGE_COVER-PERFO_OPPOSITE"
# ref_exa = "CALEN_EASEL-100X300-200G-GLOSS-LAND-12S-QFRONT-SPIRAL_BLACK-NOCOVER-BACKCARDBOARD-NOFINISH-NOEFFECT-NOPAGE"
# ref_exa = "CALEN_DESK-297X420-90G-OFF-LAND-25S-QFRONT-CARDBOARD_GREY-NOFINISH-NOEFFECT-NOPAGE-BOND_HEAD"
# ref_exa = "BRCALA4-12p-135 CB-QRV-TB-1PERF4 CO-PIQ-GC-+ 4p-300 CB-QRV-TB-PBR-NUM-J6"
# ref_exa = "BRCALA4-12p-135 DM-QRV-TT-1PERF4 CP-PIQ-GC-+ 4p-300 DM-QRV-TT-PBR-NUM-J4"


# url = Calendrier(ref_exa, "exa")[0]
# import webbrowser
# if url is not None:
#     print(url)
#     webbrowser.open(url)
# else:
#     print("Url non valide, config pas trouvée")