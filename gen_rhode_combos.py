# -*- coding: utf-8 -*-
"""RHODE - categoria COMBO (cat 41852690). 20 sets oficiais da Rhode.
Fixos = 1 produto (capa + galeria + preco). Com escolha = combo_mode (dropdown 'Combo' de
combinacoes curadas de tons reais, preco unico do set). Fotos = as originais do anuncio."""
import json
from decimal import Decimal

CAT = 41852690
B = "https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur)) * Decimal("6.5") + Decimal(320))
def g(*names): return [B + n for n in names]

SELO_TAGS = ["rhode", "hailey bieber", "combo", "kit", "beleza"]
out = []

def combo_prod(name, eur, cover_gallery, variant_rotulo, combos, descricao, bullets, seo_t, seo_d, weight=0.4):
    out.append({
        "name": name, "brand": "Rhode", "marca_header": "RHODE", "secao": "O QUE VEM NO KIT",
        "color": "combo", "price_brl": preco(eur),
        "combo_mode": True, "variant_attr": variant_rotulo,
        "combos": [{"nome": c[0] + ": " + " \u00b7 ".join(c[1]), "tons": c[1]} for c in combos],
        "gallery": cover_gallery, "imagens_por_url": True,
        "descricao": descricao, "caimento_material": bullets,
        "seo_title": seo_t[:70], "seo_description": seo_d[:160],
        "tags": SELO_TAGS, "category_id": CAT, "weight": weight, "stock": 3,
    })

def fixo_prod(name, eur, gallery, descricao, bullets, seo_t, seo_d, cor="kit", weight=0.6):
    out.append({
        "name": name, "brand": "Rhode", "marca_header": "RHODE", "secao": "O QUE VEM NO KIT",
        "color": cor, "price_brl": preco(eur), "sizes": ["\u00danico"],
        "images": gallery, "imagens_por_url": True,
        "descricao": descricao, "caimento_material": bullets,
        "seo_title": seo_t[:70], "seo_description": seo_d[:160],
        "tags": SELO_TAGS, "category_id": CAT, "weight": weight, "stock": 3,
    })

# ---------- 1. PEPTIDE PRESENT SET (escolhe 4 lip tints) ----------
combo_prod("RHODE PEPTIDE PRESENT SET", 62,
    g("peptide-present-set-main.png","peptide-present-set-hero1-mobile.jpg","peptide-present-hero1-mobile.jpg","peptide-present-hero3-mobile.jpg"),
    "Combo",
    [("Cl\u00e1ssicos",["Ribbon","Toast","Espresso","Salty Tan"]),
     ("Doces",["Sweet Pea","Jelly Bean","Raspberry Jelly","PBJ"]),
     ("Favoritos",["Toast","Ribbon","Pretzel","Raspberry Jelly"]),
     ("Tropicais",["Colada","Honey Mango","Sweet Apple","Macadamia Butter"])],
    "Edicao limitada de Natal: quatro Peptide Lip Tint embrulhados em caixinhas de ornamento com laco para pendurar. A formula premiada da Rhode derrete nos labios para um acabamento glossy, hidratado e com leve cor. Escolha abaixo o combo de 4 tons que preferir.",
    ["Kit = 4 Peptide Lip Tint (tamanho real)","Caixinhas de ornamento com laco (edicao de Natal)","Acabamento glossy, hidratado e com cor leve","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Present Set - Kit 4 Lip Tint (Natal)",
    "Kit de Natal com 4 Peptide Lip Tint da Rhode em combos de tons. Original, importado, em ate 12x na Stivali.")

# ---------- 2. THE EDITS (Blush + Lip Shape + Lip Tint) ----------
combo_prod("RHODE THE EDITS - KIT 3 PRODUTOS", 85,
    g("main-edit1-tanline-SQ.png","teacup-edit-mobile.jpg","candyapple-edits-hero1-mobile.jpg","edit-hero1-mobile.jpg","edit1-hero2-mobile.jpg","edit3-hero2-mobile.jpg","edit2-hero2-mobile.jpg"),
    "Combo",
    [("Teacup",["Blush Teacup","Lip Shape Push","Lip Tint Ribbon"]),
     ("Candy Apple",["Blush Candy Apple","Lip Shape Flex","Lip Tint Raspberry Jelly"]),
     ("Nude",["Blush Tan Line","Lip Shape Lean","Lip Tint Toast"]),
     ("Sunset",["Blush Sun Soak","Lip Shape Spin","Lip Tint Espresso"]),
     ("Pink",["Blush Piggy","Lip Shape Squeeze","Lip Tint Sweet Pea"])],
    "Um edit completo de rosto e labios com beneficios de skincare: Pocket Blush para um rubor acetinado, Peptide Lip Shape para contornar e dar volume, e Peptide Lip Tint para um brilho nutritivo com cor. Tres produtos tamanho real nos tons que voce escolher.",
    ["Kit = 3 produtos tamanho real (Blush + Lip Shape + Lip Tint)","Rubor acetinado + contorno + brilho com cor","Beneficios de skincare em cada item","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode The Edits - Kit Blush + Lip Shape + Lip Tint",
    "Kit Rhode com Pocket Blush, Peptide Lip Shape e Lip Tint nos tons que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 3. FULL RHODE KIT (fixo) ----------
fixo_prod("RHODE FULL RHODE KIT", 153,
    g("rhodekitmainimage_1.png","rhode-kit-hero-size-m-1_1.jpg","Hero-3-mobile_49a1e90a-5f83-4f16-b480-8177a4e9d26b.jpg","rhode-kit-hero-size-m_1.jpg","rhodekit-hero-mobile.jpg"),
    "Os classicos da Rhode reunidos na bubble bag oficial. Essenciais de skincare formulados para nutricao maxima da barreira, com toque sedoso e uso versatil: de manha e a noite, sozinhos ou com outros produtos, misturados a maquiagem ou na viagem.",
    ["Kit de skincare essencial da Rhode","Vem na bubble bag oficial","Nutricao da barreira - uso manha e noite","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Full Rhode Kit - Skincare na Bubble Bag",
    "Kit completo de skincare da Rhode na bubble bag oficial. Original, importado, em ate 12x na Stivali.", cor="kit skincare")

# ---------- 4. POCKET DUO (Bronze + Blush) ----------
combo_prod("RHODE POCKET DUO - BRONZE + BLUSH", 64,
    g("pocket-duo-menu.png","pocket-duo-hero3-mobile_f7df1237-3a74-460d-a8bf-4c16a4507e8b.jpg","pocket-duo-hero3-mobile_0df42c30-0485-4475-947c-aaa38d99a340.jpg","plunge-hero1-mobile_ddca1a96-fe16-4c84-bd4e-a0ee308bd6c5.jpg","pocket-duo-hero1-mobile.jpg"),
    "Combo",
    [("Plunge + Teacup",["Bronze Plunge","Blush Teacup"]),
     ("Drench + Candy Apple",["Bronze Drench","Blush Candy Apple"]),
     ("Bake + Tan Line",["Bronze Bake","Blush Tan Line"]),
     ("Sunbed + Sun Soak",["Bronze Sunbed","Blush Sun Soak"]),
     ("Pebble + Piggy",["Bronze Pebble","Blush Piggy"])],
    "Escolha o seu duo de bronzer e blush com beneficios de skincare. Pocket Bronze traz calor onde o sol naturalmente bate, com cor hidratante e buildable. Pocket Blush acorda as bochechas com um rubor acetinado e difuso. Dois produtos tamanho real nos tons que voce escolher.",
    ["Kit = Pocket Bronze + Pocket Blush (tamanho real)","Cor hidratante e buildable que dura o dia todo","Beneficios de skincare","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Pocket Duo - Bronze + Blush nos tons a escolher",
    "Duo Rhode de Pocket Bronze e Pocket Blush nos tons que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 5. POCKET BLUSH TRIO (3 blushes) ----------
combo_prod("RHODE POCKET BLUSH TRIO", 93,
    g("mainimage-SQ-blushtrio.png","blush-set-Hero_Mobile_1_6f1d056b-6bee-42de-809b-e08518f94ee4.jpg","blush-trio-piggy-Hero_Mobile_1.jpg","blush-trio-Hero_Mobile_280ce36e-cd18-440b-9604-a0bc6c3663c7.jpg","blush-collection-hero-mobile.jpg"),
    "Combo",
    [("Rosados",["Teacup","Candy Apple","Piggy"]),
     ("Nudes",["Tan Line","Toasted Teddy","Freckle"]),
     ("Vibrantes",["Sun Soak","Spicy Marg","Juice Box"]),
     ("Suaves",["Sprinkle","Sleepy Girl","Date Cake"]),
     ("Favoritos",["Teacup","Sun Soak","Plum"])],
    "Monte sua colecao de Pocket Blush em tres tons a sua escolha. O blush em creme da Rhode acorda bochechas e labios com um rubor acetinado e difuso que derrete na pele e dura o dia todo, com acabamento glowy sem sensacao oleosa. 5,3g / 0,18 oz cada.",
    ["Kit = 3 Pocket Blush (tamanho real, 5,3g cada)","Blush em creme com acabamento glowy","Hidrata e deixa as bochechas macias","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Pocket Blush Trio - 3 tons a escolher",
    "Trio de Pocket Blush em creme da Rhode nos 3 tons que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 6. SPOTWEAR TRIO (3 styles) ----------
combo_prod("RHODE SPOTWEAR TRIO", 60,
    g("spotwear-trio-main-png-2000x2000.png","spotwear-trio-hero1-mobile.jpg","spotwear-hero1-mobile-1.jpg","spotwear-set-hero4-mobile.jpg","spotwear-set-hero2-mobile.jpg"),
    "Combo",
    [("Mix 1",["Strawberry","Daisy","Bubble"]),
     ("Mix 2",["Shroom","Jelly Bean","Curve"]),
     ("Mix 3",["Strawberry","Jelly Bean","Daisy"]),
     ("Mix 4",["Bubble","Curve","Shroom"])],
    "Monte sua colecao de Spotwear em tres estilos a sua escolha. Os adesivos 100% hidrocoloide da Rhode sao clinicamente comprovados para minimizar a aparencia das espinhas, criando uma bolha protetora que absorve o excesso de oleo e protege contra agressores. 36 adesivos por cartela, 108 no total.",
    ["Kit = 3 cartelas de Spotwear (108 adesivos)","Adesivos 100% hidrocoloide","Minimiza a aparencia das espinhas","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Spotwear Trio - 3 estilos a escolher",
    "Trio de adesivos Spotwear hidrocoloide da Rhode nos 3 estilos que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 7. STARTER TRIO (fixo) ----------
fixo_prod("RHODE STARTER TRIO", 33,
    g("starter-trio-png-2000x2000.png","starter-trio-hero1-mobile.jpg","starter-trio-hero2-mobile.jpg","starter-trio-hero3-mobile_7af3cbbd-344b-48fb-9ad1-35b767f9ea3c.jpg"),
    "Bem-vinda ao mundo da Rhode. Experimente a rotina com tres passos essenciais de skincare para usar de manha e a noite. Amigavel para todos os tipos de pele e formulado com ingredientes eficazes para o glaze assinatura da Rhode e uma barreira nutrida.",
    ["Kit = 3 minis: Pineapple Refresh, Glazing Milk e Barrier Butter (15 mL cada)","Rotina completa de skincare para iniciar","Para todos os tipos de pele","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Starter Trio - 3 minis de skincare",
    "Trio inicial de skincare da Rhode: Pineapple Refresh, Glazing Milk e Barrier Butter. Original, importado, em ate 12x na Stivali.", cor="3 minis")

# ---------- 8. PEPTIDE LIP COMBOS (Lip Shape + Lip Tint) ----------
combo_prod("RHODE PEPTIDE LIP COMBOS", 56,
    g("lip-duo-main-ribbon.png","lip-duo-hero-m-1.jpg","lip-duo-hero-m.jpg","lip-duo-hero-m-2.jpg"),
    "Combo",
    [("Ribbon",["Lip Shape Push","Lip Tint Ribbon"]),
     ("Raspberry",["Lip Shape Flex","Lip Tint Raspberry Jelly"]),
     ("Toast",["Lip Shape Lean","Lip Tint Toast"]),
     ("Espresso",["Lip Shape Spin","Lip Tint Espresso"]),
     ("Sweet Pea",["Lip Shape Squeeze","Lip Tint Sweet Pea"])],
    "Monte seu combo de labios para um look diario e sem esforco. Peptide Lip Shape combina cor soft-focus e skincare de alta performance para criar efeito contornado e realcar o volume. Peptide Lip Tint derrete nos labios com cor e brilho rico, deixando-os hidratados e macios. Dois produtos tamanho real nos tons a escolher.",
    ["Kit = Peptide Lip Shape + Peptide Lip Tint (tamanho real)","Contorno + brilho com cor","Hidrata e realca o volume dos labios","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Lip Combos - Lip Shape + Lip Tint",
    "Combo Rhode de Peptide Lip Shape e Lip Tint nos tons que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 9. SUN-KISSED SET (Highlight + Bronze) ----------
combo_prod("RHODE SUN-KISSED SET", 67,
    g("sun-kissed-set-main.png","sun-kissed-set-hero3-mobile.jpg","sun-kissed-set-hero3-mobile_bc2c2827-9432-427b-9e8a-60663ca4a78b.jpg","sun-kissed-set-hero2-mobile.jpg","sun-kissed-set-hero1-mobile.jpg"),
    "Combo",
    [("Tom 01",["Highlight Milk 01","Bronze Plunge"]),
     ("Tom 02",["Highlight Milk 02","Bronze Drench"]),
     ("Tom 03",["Highlight Milk 03","Bronze Bake"]),
     ("Tom 04",["Highlight Milk 04","Bronze Sunbed"])],
    "Escolha seu combo de iluminador e bronzer para um look radiante e sun-kissed. Highlight Milk e um luminizador hibrido que realca a pele e a maquiagem com brilho naturalmente luminoso. Pocket Bronze entrega cor hidratante e buildable que dura o dia todo. Dois produtos tamanho real nos tons a escolher.",
    ["Kit = Highlight Milk + Pocket Bronze (tamanho real)","Brilho luminoso + calor sun-kissed","Cor hidratante e buildable","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Sun-Kissed Set - Highlight Milk + Bronze",
    "Set Rhode de Highlight Milk e Pocket Bronze nos tons que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 10. PEPTIDE LIP TREATMENT SET (3 aromas) ----------
combo_prod("RHODE PEPTIDE LIP TREATMENT SET", 72,
    g("trio-plt-main.png","strawberry-glaze-hero1-mobile-1.jpg","strawberry-glaze-hero2-mobile_835b10c7-da00-4baa-bab2-83807545b238.jpg","strawberry-glaze-hero3-mobile-1.jpg","trio-salty-jelly-strawb-hero3-mobile.jpg"),
    "Combo",
    [("Doces",["Strawberry Glaze","Rhode Vanilla","Watermelon Slice"]),
     ("Gourmet",["Salted Caramel","Rhode Vanilla","Strawberry Glaze"]),
     ("Frutados",["Watermelon Slice","Strawberry Glaze","Salted Caramel"]),
     ("Vanilla Lovers",["Rhode Vanilla","Salted Caramel","Watermelon Slice"])],
    "Monte sua colecao de Peptide Lip Treatment em tres aromas a sua escolha. A formula nutritiva hidrata e repoe os labios com acabamento glossy de alto brilho, na formula aprimorada - mesmo gloss nutritivo de sempre, com textura suave e duradoura. 10 ml / 0,3 fl oz cada.",
    ["Kit = 3 Peptide Lip Treatment (tamanho real, 10 ml cada)","Gloss nutritivo de alto brilho","Formula aprimorada, textura duradoura","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Lip Treatment Set - 3 aromas a escolher",
    "Set Rhode com 3 Peptide Lip Treatment nos aromas que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 11. SOFT GLAM SET (Highlight + Bronze + Mist fixo) ----------
combo_prod("RHODE SOFT GLAM SET", 90,
    g("soft-glam-set-main.png","soft-glam-set-hero2-mobile.jpg","soft-glam-set-hero3-mobile.jpg","soft-glam-set-hero1-mobile.jpg","soft-glam-set-hero4-mobile.jpg"),
    "Combo",
    [("Tom 01",["Highlight Milk 01","Bronze Plunge","Little Glazing Mist"]),
     ("Tom 02",["Highlight Milk 02","Bronze Drench","Little Glazing Mist"]),
     ("Tom 03",["Highlight Milk 03","Bronze Bake","Little Glazing Mist"]),
     ("Tom 04",["Highlight Milk 04","Bronze Sunbed","Little Glazing Mist"])],
    "Tres essenciais hidratantes para um glam suave e sem esforco: Highlight Milk para realcar pele e maquiagem com brilho perolado, Pocket Bronze para o calor sun-kissed, e Little Glazing Mist para hidratar e refrescar o look. Highlight e Bronze nos tons a escolher; Mist incluso.",
    ["Kit = Highlight Milk + Pocket Bronze + Little Glazing Mist (30 mL)","Brilho perolado + calor + hidratacao","Highlight e Bronze nos tons a escolher","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Soft Glam Set - Highlight + Bronze + Mist",
    "Set Rhode de Highlight Milk, Pocket Bronze e Little Glazing Mist. Tons a escolher. Original, importado, ate 12x na Stivali.")

# ---------- 12. POCKET BLUSH SET (escolhe 6 blushes) ----------
combo_prod("RHODE POCKET BLUSH SET - KIT 6 TONS", 180,
    g("main_image_-_SQ_-_blush_set_small_16964444-342e-4436-ae5a-7f8990284bd6.png","Blush-Set-Hero-1-mobile_5126878a-1704-4fbb-8983-efe956c0eedd.jpg","Piggy-Hero-1_Mobile.jpg","DateCakeDuo-Hero_Mobile.jpg","blush-collection-hero-mobile.jpg"),
    "Combo",
    [("Cole\u00e7\u00e3o Rosa",["Teacup","Candy Apple","Piggy","Sun Soak","Plum","Juice Box"]),
     ("Cole\u00e7\u00e3o Nude",["Tan Line","Toasted Teddy","Freckle","Date Cake","Sleepy Girl","Sprinkle"]),
     ("Cole\u00e7\u00e3o Completa",["Teacup","Candy Apple","Tan Line","Sun Soak","Piggy","Spicy Marg"]),
     ("Best Sellers",["Teacup","Candy Apple","Sun Soak","Piggy","Tan Line","Toasted Teddy"])],
    "Monte sua colecao de Pocket Blush em seis tons a sua escolha. O blush em creme da Rhode acorda bochechas e labios com um rubor acetinado e difuso que derrete na pele e dura o dia todo, com acabamento glowy sem sensacao oleosa. 5,3g / 0,18 oz cada.",
    ["Kit = 6 Pocket Blush (tamanho real, 5,3g cada)","Blush em creme com acabamento glowy","Hidrata e deixa as bochechas macias","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Pocket Blush Set - Kit 6 tons a escolher",
    "Kit Rhode com 6 Pocket Blush em creme nos tons que voce escolher. Original, importado, em ate 12x na Stivali.", weight=0.6)

# ---------- 13. THE DUOS (Blush + Lip Tint) ----------
combo_prod("RHODE THE DUOS - BLUSH + LIP TINT", 57,
    g("main-duo-teacup-pretzel-SQ.png","duos-hero3-mobile.jpg","duos-hero5-mobile.jpg","duos-hero1-mobile.jpg","duos-hero6-mobile.jpg","duos-hero7-mobile.jpg","duos-hero4-mobile.jpg","duos-hero2-mobile.jpg"),
    "Combo",
    [("Teacup + Ribbon",["Blush Teacup","Lip Tint Ribbon"]),
     ("Candy Apple + Raspberry",["Blush Candy Apple","Lip Tint Raspberry Jelly"]),
     ("Tan Line + Toast",["Blush Tan Line","Lip Tint Toast"]),
     ("Sun Soak + Espresso",["Blush Sun Soak","Lip Tint Espresso"]),
     ("Piggy + Sweet Pea",["Blush Piggy","Lip Tint Sweet Pea"])],
    "Escolha seu duo de Pocket Blush e Peptide Lip Tint para um look diario e sem esforco. Pocket Blush acorda bochechas e labios com rubor acetinado; Peptide Lip Tint derrete nos labios com cor e brilho rico, deixando-os hidratados e macios. Dois produtos tamanho real nos tons a escolher.",
    ["Kit = Pocket Blush + Peptide Lip Tint (tamanho real)","Rubor acetinado + brilho com cor","Beneficios de skincare","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode The Duos - Blush + Lip Tint nos tons a escolher",
    "Duo Rhode de Pocket Blush e Peptide Lip Tint nos tons que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 14. PEPTIDE LIP SHAPE SET (escolhe 4) ----------
combo_prod("RHODE PEPTIDE LIP SHAPE SET - KIT 4 TONS", 122,
    g("SET-pls-main-png-sq.png","set-pls-hero-m_2x_09ad6ac1-b22b-428b-a892-b1278d92a709.jpg","set-pls-hero2-m.jpg","set-pls-hero-m_3cc6e29d-24e7-4793-8719-4b04e650c188.jpg","set-pls-hero4-m.jpg"),
    "Combo",
    [("Naturais",["Push","Lean","Balance","Move"]),
     ("Marcados",["Flex","Spin","Twist","Press"]),
     ("Favoritos",["Push","Flex","Lean","Spin"]),
     ("Completo",["Jump","Squeeze","Push","Move"])],
    "Monte sua colecao de Peptide Lip Shape em quatro tons a sua escolha. O lip shaper combina cor soft-focus e skincare de alta performance para dar dimensao aos labios. Mais cremoso e sem esforco que um lapis, desliza criando efeito contornado e entrega ingredientes que realcam o volume. 0,75g cada.",
    ["Kit = 4 Peptide Lip Shape (tamanho real, 0,75g cada)","Contorno cremoso soft-focus","Realca o volume dos labios","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Lip Shape Set - Kit 4 tons a escolher",
    "Kit Rhode com 4 Peptide Lip Shape nos tons que voce escolher. Original, importado, em ate 12x na Stivali.")

# ---------- 15. REFRESH SET (Eye Prep style + Lip Boost scent + Mist fixo) ----------
combo_prod("RHODE REFRESH SET", 83,
    g("refresh-set-main.png","refresh-set-hero1-mobile.jpg","refresh-set-hero2-mobile.jpg","refresh-set-hero3-mobile.jpg","refresh-set-hero4-mobile.jpg"),
    "Combo",
    [("R Icon + Cherry Vanilla Cola",["Eye Prep R Icon","Lip Boost Cherry Vanilla Cola","Little Glazing Mist"]),
     ("Rhode Logo + Cherry Vanilla Cola",["Eye Prep Rhode Logo","Lip Boost Cherry Vanilla Cola","Little Glazing Mist"]),
     ("R Icon + Sugarmint",["Eye Prep R Icon","Lip Boost Sugarmint","Little Glazing Mist"]),
     ("Rhode Logo + Sugarmint",["Eye Prep Rhode Logo","Lip Boost Sugarmint","Little Glazing Mist"])],
    "Tres essenciais para um refresh rapido entre compromissos: Peptide Eye Prep para desinchar e iluminar a area dos olhos, Peptide Lip Boost para preencher e hidratar os labios, e Little Glazing Mist para borrifar a qualquer hora. Escolha o estilo do Eye Prep e o aroma do Lip Boost; Mist incluso.",
    ["Kit = Peptide Eye Prep + Peptide Lip Boost + Little Glazing Mist","Desincha os olhos + preenche os labios + hidrata","Estilo e aroma a escolher","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Refresh Set - Eye Prep + Lip Boost + Mist",
    "Set Rhode de Peptide Eye Prep, Lip Boost e Little Glazing Mist. Estilo e aroma a escolher. Original, importado, ate 12x.")

# ---------- 16. PEPTIDE EYE PREP SET (fixo - os 2 estilos) ----------
fixo_prod("RHODE PEPTIDE EYE PREP SET", 62,
    g("eyeprep-r-icon-main-png-2000x2000-1.png","eye-prep-set-hero1-mobile.jpg","eye-prep-set-hero2-mobile.jpg","eye-prep-r-hero1-mobile_4fcc0fdb-101c-4017-b67b-3e53f6db7d95.jpg","eye-prep-set-hero4-mobile.jpg"),
    "Os dois estilos de Peptide Eye Prep juntos em um set. Os patches de hidrogel gelado desincham e iluminam a area dos olhos enquanto ajudam a reduzir a aparencia de linhas finas e olheiras. Use na rotina, para preparar a maquiagem ou leve para qualquer lugar.",
    ["Kit = 2 estilos de Peptide Eye Prep: rhode logo (6 pares) + r icon (6 pares)","Patches de hidrogel gelado","Desincham e iluminam a area dos olhos","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Eye Prep Set - 2 estilos",
    "Set Rhode com os 2 estilos de Peptide Eye Prep (rhode logo + r icon). Original, importado, em ate 12x na Stivali.", cor="2 estilos")

# ---------- 17. BARRIER SET (fixo) ----------
fixo_prod("RHODE BARRIER SET", 115,
    g("barrier-set-main.png","barrier-set-hero-mobile_6c90acda-d1f0-4122-a87f-5a72f30632e7.jpg","barrier-set-hero-mobile.jpg","barrier-set-hero-mobile-1.jpg"),
    "Tres formulas essenciais que nutrem a barreira da pele para entregar um resultado glazed e glowy. A colecao trabalha em conjunto para preparar, glaze e confortar a pele, encaixando na rotina de manha e noite - segura para todos os tipos de pele.",
    ["Kit = 3 produtos tamanho real: Glazing Milk, Peptide Glazing Fluid e Barrier Restore Cream","Nutre a barreira - pele glazed e glowy","Para todos os tipos de pele","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Barrier Set - 3 produtos de skincare",
    "Set Rhode de skincare: Glazing Milk, Peptide Glazing Fluid e Barrier Restore Cream. Original, importado, ate 12x na Stivali.", cor="3 produtos")

# ---------- 18. TRAVEL SET (fixo) ----------
fixo_prod("RHODE TRAVEL SET", 137,
    g("travel-set-mist-main.png","travel-set-hero4-mobile_eb139350-58ca-449e-b824-db838436adbb.jpg","travel-set-hero-m_ed8508e4-8657-4149-8c2d-0de5200d0c0c.jpg","travel-set-hero1-mobile.jpg"),
    "Leve a rotina Rhode para qualquer lugar. O set de seis minis de skincare mantem a pele hidratada e glazed da decolagem ao pouso. Use de manha e a noite, sozinhos ou com outros produtos, e misture com a maquiagem.",
    ["Kit = 6 minis: Pineapple Refresh, Glazing Mist, Glazing Milk, Peptide Glazing Fluid, Barrier Restore Cream e Barrier Butter","Tamanhos de viagem","Pele hidratada e glazed","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Travel Set - 6 minis de skincare",
    "Set de viagem Rhode com 6 minis de skincare essenciais. Original, importado, em ate 12x na Stivali.", cor="6 minis")

# ---------- 19. BIRTHDAY SET (fixo - limited) ----------
fixo_prod("RHODE BIRTHDAY SET", 72,
    g("bday-set-2026-main.png","bday-set-2026-hero1-mobile.png","bday-set-2026-hero6-mobile.png","bday-set-2026-hero2-mobile.png","bday-set-2026-hero4-mobile.png","bday-set-2026-hero5-mobile.png"),
    "Essenciais de labios e bochechas da capsula de aniversario de 30 anos da Hailey. Set navy de edicao limitada com Pocket Plush nos tons Baldwin e Tucson para um rubor aveludado e matte, e Peptide Lip Boost em Cherry Vanilla Cola, uma mascara labial plumping em tom rosa cereja translucido. Tudo em uma caixa navy especial.",
    ["Kit = Pocket Plush Baldwin + Pocket Plush Tucson + Peptide Lip Boost Cherry Vanilla Cola","Edicao limitada - caixa navy de aniversario","Rubor aveludado matte + lip boost plumping","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Birthday Set - Edicao Limitada Navy",
    "Set de aniversario Rhode (edicao limitada): Pocket Plush Baldwin e Tucson + Lip Boost Cherry Vanilla Cola. Original, ate 12x.", cor="edicao limitada")

# ---------- 20. CARRY KIT (Eye Prep style + fixos) ----------
combo_prod("RHODE CARRY KIT", 104,
    g("carry-kit-main_e9ec1174-36ad-4cb0-bf64-2d933137aa3a.png","carry-kit-hero2-mobile.png","carry-kit-hero3-mobile.png","carry-kit-hero4-mobile.png","carry-kit-hero4-desktop_de8c0383-2512-4836-a2ac-334e0fed5a7c.png"),
    "Estilo Eye Prep",
    [("R Icon",["Eye Prep R Icon","Lip Boost Cherry Vanilla Cola","Carry Case"]),
     ("Rhode Logo",["Eye Prep Rhode Logo","Lip Boost Cherry Vanilla Cola","Carry Case"])],
    "Os favoritos de skincare da Hailey para preparar e preencher em qualquer lugar. Kit de edicao limitada com Peptide Eye Prep para desinchar e iluminar os olhos e Peptide Lip Boost para preencher os labios instantaneamente e ao longo do tempo. Tudo na Carry Case de edicao limitada. Escolha o estilo do Eye Prep.",
    ["Kit = Peptide Eye Prep + Peptide Lip Boost Cherry Vanilla Cola + Carry Case","Edicao limitada","Desincha os olhos + preenche os labios","Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Carry Kit - Eye Prep + Lip Boost + Carry Case",
    "Kit Rhode de edicao limitada: Peptide Eye Prep, Lip Boost e Carry Case. Estilo a escolher. Original, importado, ate 12x.")

json.dump(out, open("/home/claude/nuvemshop-stock-sync/rhode_combos.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
nc = sum(1 for p in out if p.get("combo_mode"))
print(f"{len(out)} produtos ({nc} com combos, {len(out)-nc} fixos) | cat {CAT}")
for p in out:
    tipo = f"{len(p['combos'])} combos" if p.get("combo_mode") else "fixo"
    print(f"  R$ {p['price_brl']:>8.2f} | {tipo:9} | {p['name']}")
