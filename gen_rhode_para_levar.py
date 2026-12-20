# -*- coding: utf-8 -*-
"""RHODE - categoria Para Levar (cat 41853427). Mix: pecas unicas + combos (dropdown).
Reaproveita blush(13), highlight(4) e cleanser de lotes anteriores. Fotos originais da Rhode.
rhode-mirror fica de fora (esgotado na origem)."""
import json
from decimal import Decimal
CAT = 41853427
CAT_BOCHECHA = 41851829
B = "https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur)) * Decimal("6.5") + Decimal(320))
TAGS = ["rhode", "hailey bieber", "para levar", "beleza"]
out = []

def combo(name, cvs, attr, descricao, bullets, seo_t, seo_d, weight=0.2, cats=None, secao="BENEF\u00cdCIOS"):
    p = {"name": name, "brand": "Rhode", "marca_header": "RHODE", "secao": secao,
         "color": "opcoes", "price_brl": cvs[0]["price_brl"],
         "variant_attr": attr, "single_attr": True, "color_variants": cvs,
         "descricao": descricao, "caimento_material": bullets,
         "seo_title": seo_t[:70], "seo_description": seo_d[:160],
         "tags": TAGS, "sizes": ["\u00danico"], "category_id": CAT, "weight": weight, "stock": 3}
    if cats: p["category_ids"] = cats
    out.append(p)

def unico(name, eur, imgs, descricao, bullets, seo_t, seo_d, cor, weight=0.3, secao="DESCRI\u00c7\u00c3O"):
    out.append({"name": name, "brand": "Rhode", "marca_header": "RHODE", "secao": secao,
        "color": cor, "price_brl": preco(eur), "sizes": ["\u00danico"],
        "images": [B + n for n in imgs], "imagens_por_url": True,
        "descricao": descricao, "caimento_material": bullets,
        "seo_title": seo_t[:70], "seo_description": seo_d[:160],
        "tags": TAGS, "category_id": CAT, "weight": weight, "stock": 3})

def combo_fixo(name, eur, gallery, combos_list, attr, descricao, bullets, seo_t, seo_d, weight=0.3):
    """combo de preco unico (ex.: pocket duo): combo_mode com galeria do set."""
    out.append({"name": name, "brand": "Rhode", "marca_header": "RHODE", "secao": "O QUE VEM NO KIT",
        "color": "combo", "price_brl": preco(eur),
        "combo_mode": True, "variant_attr": attr,
        "combos": [{"nome": c[0] + ": " + " \u00b7 ".join(c[1]), "tons": c[1]} for c in combos_list],
        "gallery": [B + n for n in gallery], "imagens_por_url": True,
        "descricao": descricao, "caimento_material": bullets,
        "seo_title": seo_t[:70], "seo_description": seo_d[:160],
        "tags": TAGS, "category_id": CAT, "weight": weight, "stock": 3})

# 1) POCKET BLUSH (13 cores) - reaproveita fotos
blush_cvs = json.load(open("/home/claude/nuvemshop-stock-sync/rhode_pocket_blush.json"))[0]["color_variants"]
for cv in blush_cvs: cv["price_brl"] = 534.5
combo("RHODE POCKET BLUSH", blush_cvs, "Cor",
    "Blush em creme on-the-go da Rhode: acorda bochechas e labios com um rubor acetinado e difuso que derrete na pele e dura o dia todo, com acabamento glowy sem sensacao oleosa. Escolha a cor - a foto muda conforme o tom. 5,3g / 0,18 oz.",
    ["Blush em creme (13 tons)","Acabamento glowy, hidrata as bochechas","A foto muda conforme a cor escolhida","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Pocket Blush - 13 cores", "Pocket Blush em creme da Rhode, 13 cores com foto por tom. Original, importado, em ate 12x na Stivali.", weight=0.1)

# 2) GLAZING MILK (2 tamanhos)
combo("RHODE GLAZING MILK",
    [{"cor":"Big (4.2 oz)","price_brl":593.0,"img":B+"glazing-milk-sq.png"},
     {"cor":"Little (1.7 oz)","price_brl":489.0,"img":B+"little-milk-menu-png-2000x2000.png"}],
    "Tamanho",
    "Glazing Milk da Rhode: leite hidratante leve que prepara e nutre a pele para o glaze assinatura da marca. Disponivel em dois tamanhos.",
    ["Leite hidratante preparador","Glaze assinatura da Rhode","2 tamanhos: Big (4.2 oz) e Little (1.7 oz)","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Glazing Milk - 2 tamanhos", "Glazing Milk da Rhode em 2 tamanhos. Hidratacao e glaze. Original, importado, em ate 12x na Stivali.", weight=0.2)

# 3) PEPTIDE LIP BOOST (2 aromas disponiveis; cherry esgotado) - tambem na cat Bochecha+Labios
combo("RHODE PEPTIDE LIP BOOST",
    [{"cor":"Sugarmint","price_brl":515.0,"img":B+"main-png-plb-sugarmint.png"},
     {"cor":"Sem Aroma","price_brl":515.0,"img":B+"main-png-plb-unscented.png"}],
    "Aroma",
    "Mascara labial plumping da Rhode que realca o volume dos labios instantaneamente e ao longo do tempo. Formula balmy de toque confortavel. Escolha o aroma: Sugarmint ou Sem Aroma.",
    ["Mascara labial plumping","Realca o volume dos labios","2 aromas: Sugarmint e Sem Aroma","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Lip Boost - 2 aromas", "Peptide Lip Boost da Rhode, mascara labial plumping. Sugarmint ou sem aroma. Original, importado, ate 12x.",
    weight=0.1, cats=[CAT, CAT_BOCHECHA])

# 4) CARRY CASE (unico)
unico("RHODE CARRY CASE", 50,
    ["carry-case-main.png","260910_RHODE_BDAY_04_BATHROOM_160_11-1.png","0926-3_Q3Product_Bag_Navy_HBBday_00251.png","carry-case-hero2-mobile.jpg","IMG-3.png"],
    "Carry Case de edicao limitada da Rhode: necessaire compacta para levar seus produtos favoritos a qualquer lugar. Acabamento premium para prep e plump on-the-go.",
    ["Necessaire / case de edicao limitada","Compacta, ideal para viagem","Acabamento premium","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Carry Case - edicao limitada", "Carry Case da Rhode, necessaire compacta de edicao limitada. Original, importado, em ate 12x na Stivali.", "edicao limitada", weight=0.3)

# 5) POCKET DUO (combo fixo: 7 pares bronze+blush)
combo_fixo("RHODE POCKET DUO - BRONZE + BLUSH", 64,
    ["pocket-duo-menu.png","pocket-duo-hero3-mobile_f7df1237-3a74-460d-a8bf-4c16a4507e8b.jpg","pocket-duo-hero3-mobile_0df42c30-0485-4475-947c-aaa38d99a340.jpg","plunge-hero1-mobile_ddca1a96-fe16-4c84-bd4e-a0ee308bd6c5.jpg","pocket-duo-hero1-mobile.jpg"],
    [("Plunge + Teacup",["Bronze Plunge","Blush Teacup"]),
     ("Drench + Candy Apple",["Bronze Drench","Blush Candy Apple"]),
     ("Bake + Tan Line",["Bronze Bake","Blush Tan Line"]),
     ("Sunbed + Sun Soak",["Bronze Sunbed","Blush Sun Soak"]),
     ("Pebble + Piggy",["Bronze Pebble","Blush Piggy"]),
     ("Anklet + Freckle",["Bronze Anklet","Blush Freckle"]),
     ("Sip + Toasted Teddy",["Bronze Sip","Blush Toasted Teddy"])],
    "Combo",
    "Escolha seu duo de Pocket Bronze e Pocket Blush com beneficios de skincare, por um preco unico. Bronze traz calor onde o sol naturalmente bate; Blush acorda as bochechas com rubor acetinado. Dois produtos tamanho real.",
    ["Kit = Pocket Bronze + Pocket Blush (tamanho real)","Cor hidratante e buildable","7 combinacoes para escolher","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Pocket Duo - Bronze + Blush", "Duo Rhode de Pocket Bronze e Pocket Blush, 7 combinacoes. Original, importado, em ate 12x na Stivali.")

# 6) PINEAPPLE REFRESH CLEANSER (2 tamanhos) - reaproveita
cl = [p for p in json.load(open("/home/claude/nuvemshop-stock-sync/rhode_maisvendidos.json")) if "CLEANSER" in p["name"]][0]
combo("RHODE PINEAPPLE REFRESH CLEANSER", cl["color_variants"], "Tamanho",
    "Gel de limpeza Pineapple Refresh da Rhode: limpa suavemente removendo impurezas e maquiagem, deixando a pele fresca e preparada. Disponivel em dois tamanhos.",
    ["Gel de limpeza facial","Pele fresca e preparada","2 tamanhos: Big (5 oz) e Little (1.35 oz)","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Pineapple Refresh Cleanser - 2 tamanhos", "Gel de limpeza Pineapple Refresh da Rhode em 2 tamanhos. Original, importado, em ate 12x na Stivali.", weight=0.3)

# 7) SPOTWEAR (solo ou trio) - precos diferentes por opcao
sw_solo = [("Strawberry","spotwear-strawberry-main-png-2000x2000.png"),("Daisy","spotwear-daisy-main-png-2000x2000.png"),
    ("Bubble","spotwear-bubble-main-png-2000x2000.png"),("Shroom","spotwear-shroom-main-png-2000x2000.png"),
    ("Jelly Bean","spotwear-jellybean-main-png-2000x2000.png"),("Curve","spotwear-curve-main-png-2000x2000.png")]
sw_trios = [("Trio Mix 1 (Strawberry+Daisy+Bubble)","spotwear-trio-main-png-2000x2000.png"),
    ("Trio Mix 2 (Shroom+Jelly Bean+Curve)","spotwear-trio-hero1-mobile.jpg"),
    ("Trio Mix 3 (Strawberry+Jelly Bean+Daisy)","spotwear-set-hero4-mobile.jpg"),
    ("Trio Mix 4 (Bubble+Curve+Shroom)","spotwear-set-hero2-mobile.jpg")]
sw_cvs = [{"cor":"Solo "+n,"price_brl":456.5,"img":B+f} for n,f in sw_solo] + \
         [{"cor":n,"price_brl":710.0,"img":B+f} for n,f in sw_trios]
combo("RHODE SPOTWEAR", sw_cvs, "Op\u00e7\u00e3o",
    "Adesivos 100% hidrocoloide da Rhode, clinicamente comprovados para minimizar a aparencia das espinhas. Escolha SOLO (1 cartela, mais barato) ou um TRIO (3 cartelas, preco de kit). 36 adesivos por cartela.",
    ["Adesivos 100% hidrocoloide (36 por cartela)","Minimiza a aparencia das espinhas","Solo (1 cartela) ou Trio (3 cartelas)","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Spotwear - solo ou trio", "Adesivos Spotwear da Rhode: escolha solo ou trio. Original, importado, em ate 12x na Stivali.", weight=0.1)

# 8) PEPTIDE GLAZING FLUID (2 tamanhos)
combo("RHODE PEPTIDE GLAZING FLUID",
    [{"cor":"Big (1.7 oz)","price_brl":593.0,"img":B+"glaze-2000x2000_1.png"},
     {"cor":"Little (0.5 oz)","price_brl":489.0,"img":B+"mini-pgf-main_fbf91f2d-be27-4119-b22f-d8cb3a7ad29e.png"}],
    "Tamanho",
    "Peptide Glazing Fluid da Rhode: serum hidratante que entrega o glaze assinatura da marca e nutre a barreira da pele. Disponivel em dois tamanhos.",
    ["Serum hidratante glazing","Nutre a barreira da pele","2 tamanhos: Big (1.7 oz) e Little (0.5 oz)","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Glazing Fluid - 2 tamanhos", "Peptide Glazing Fluid da Rhode em 2 tamanhos. Glaze e hidratacao. Original, importado, ate 12x.", weight=0.2)

# 9) HIGHLIGHT MILK (4 tons) - reaproveita
hl_cvs = json.load(open("/home/claude/nuvemshop-stock-sync/rhode_highlight_milk.json"))[0]["color_variants"]
for cv in hl_cvs: cv["price_brl"] = 560.5
combo("RHODE HIGHLIGHT MILK", hl_cvs, "Tom",
    "Highlight Milk da Rhode: luminizador hibrido que realca pele e maquiagem com brilho naturalmente luminoso. Escolha o tom - a foto muda conforme a opcao.",
    ["Luminizador hibrido","Brilho naturalmente luminoso","4 tons (01 a 04), foto por tom","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Highlight Milk - 4 tons", "Highlight Milk da Rhode, luminizador em 4 tons com foto por tom. Original, importado, ate 12x.", weight=0.1)

# 10) TERRY TOWEL (unico)
unico("RHODE TERRY TOWEL", 65,
    ["towel-main.png","FINAL-towel-hero2-mobile.jpg","FINAL-towel-hero4-mobile.jpg","FINAL-towel-hero3-mobile.jpg","towel-hero1-mobile.jpg"],
    "Terry Towel da Rhode: toalha de rosto macia e absorvente, ideal para a rotina de skincare. Material terry de toque suave que cuida da pele ao secar.",
    ["Toalha de rosto em terry macio","Absorvente e delicada com a pele","Ideal para a rotina de skincare","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Terry Towel - toalha de rosto", "Terry Towel da Rhode, toalha de rosto macia para skincare. Original, importado, em ate 12x na Stivali.", "unico", weight=0.3)

# 11) BARRIER RESTORE CREAM (2 tamanhos)
combo("RHODE BARRIER RESTORE CREAM",
    [{"cor":"Big (1.7 oz)","price_brl":593.0,"img":B+"brc-2000x2000_1.png"},
     {"cor":"Little (1.0 oz)","price_brl":489.0,"img":B+"mini-brc-main_a8fc3f37-b664-4fd9-865f-d18f60a76ac2.png"}],
    "Tamanho",
    "Barrier Restore Cream da Rhode: creme reparador rico que conforta e nutre a barreira da pele, deixando-a hidratada e glazed. Disponivel em dois tamanhos.",
    ["Creme reparador da barreira","Pele hidratada e glazed","2 tamanhos: Big (1.7 oz) e Little (1.0 oz)","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Barrier Restore Cream - 2 tamanhos", "Barrier Restore Cream da Rhode em 2 tamanhos. Repara a barreira. Original, importado, ate 12x.", weight=0.2)

# 12) SPOT CASE (unico)
unico("RHODE SPOT CASE", 21,
    ["spot-case-main-png-2000x2000.png","spot-case-hero5-mobile.jpg","spot-case-hero1-mobile.jpg","spot-case-hero2-mobile.jpg","spot-case-hero4-mobile.jpg","spot-case-hero3-mobile.jpg"],
    "Spot Case da Rhode: estojo compacto para guardar e levar seus adesivos Spotwear a qualquer lugar, sempre a mao para quando precisar.",
    ["Estojo para adesivos Spotwear","Compacto, ideal para levar na bolsa","Pratico para o dia a dia","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Spot Case - estojo para Spotwear", "Spot Case da Rhode, estojo compacto para os adesivos Spotwear. Original, importado, em ate 12x.", "unico", weight=0.1)

# 13) PEPTIDE EYE PREP (2 estilos disponiveis)
combo("RHODE PEPTIDE EYE PREP",
    [{"cor":"R Icon","price_brl":534.5,"img":B+"eyeprep-r-icon-main-png-2000x2000.png"},
     {"cor":"Rhode Logo","price_brl":534.5,"img":B+"eyeprep-rhode-main-png-2000x2000.png"}],
    "Estilo",
    "Peptide Eye Prep da Rhode: patches de hidrogel gelado que desincham e iluminam a area dos olhos, ajudando a reduzir a aparencia de linhas finas e olheiras. Escolha o estilo (6 pares).",
    ["Patches de hidrogel gelado (6 pares)","Desincham e iluminam os olhos","2 estilos: R Icon e Rhode Logo","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Eye Prep - 2 estilos", "Peptide Eye Prep da Rhode, patches de hidrogel. R Icon ou Rhode Logo. Original, importado, ate 12x.", weight=0.1)

# 14) SNAP-ON LIP CASE (case grey + lip tint opcional, preco extra)
snap = [{"cor":"Somente a Case (Grey)","price_brl":710.0,"img":B+"snap-on-grey-main-no-lip.png"}]
for tom in ["Ribbon","Toast","Raspberry Jelly","PBJ"]:
    snap.append({"cor":"Case + Lip Tint "+tom,"price_brl":879.0,"img":B+"snap-on-grey-main.png"})
combo("RHODE SNAP-ON LIP CASE", snap, "Op\u00e7\u00e3o",
    "Snap-On Lip Case da Rhode (cor Grey): acessorio para celular que acopla seu Peptide Lip Tint ao aparelho, sempre a mao. Escolha SOMENTE A CASE ou CASE + LIP TINT (com valor adicional) em um dos tons disponiveis.",
    ["Acessorio de celular (cor Grey)","Acopla o Peptide Lip Tint ao aparelho","Opcao so a case ou case + lip tint (extra)","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Snap-On Lip Case - Grey", "Snap-On Lip Case da Rhode (grey), com opcao de adicionar Lip Tint. Original, importado, em ate 12x na Stivali.", weight=0.2)

json.dump(out, open("/home/claude/nuvemshop-stock-sync/rhode_para_levar.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
nc = sum(1 for p in out if p.get("color_variants") or p.get("combo_mode"))
print(f"{len(out)} produtos ({nc} com opcoes/combo, {len(out)-nc} unicos) | cat {CAT}")
for p in out:
    if p.get("combo_mode"): t=f"{len(p['combos'])} combos"
    elif p.get("color_variants"): t=f"{len(p['color_variants'])} opcoes"
    else: t="unico"
    print(f"  R$ {p['price_brl']:>7.2f} | {t:9} | {p['name']}")
