# -*- coding: utf-8 -*-
"""RHODE PEPTIDE LIP TINT (KIT 4 TONS) -> rhode_lip_tint.json (cat 41842392 Mais Vendidos).
1 anuncio tipo KIT: atributo 'Combo' com 6 opcoes, cada uma = kit pronto de 4 tons, preco unico R$931.
A galeria traz TODAS as fotos dos 9 tons para a cliente ver as opcoes (sem foto por combo)."""
import json
CAT = 41842392
IMGBASE = "https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
PRECO_KIT = 931.0  # leve 4 (preco de kit igual ao anuncio original)

# (tom, arquivo da foto)
TOMS = [
    ("Sweet Pea", "sweet-pea-main.png"),
    ("Jelly Bean", "JB-square.png"),
    ("Ribbon", "flatlay-square.png"),
    ("Pretzel", "pretzel-main_6426d8b6-d5d4-4180-9ec8-97c4b6672cad.png"),
    ("Toast", "toast-flatlay-square.png"),
    ("Salty Tan", "mainimage-saltytan-SQ.png"),
    ("Raspberry Jelly", "flatlay-square-rasp.png"),
    ("PBJ", "PBJ-main.png"),
    ("Espresso", "esp-flatlay-square.png"),
]
tons_txt = ", ".join(t[0] for t in TOMS)
gallery = [IMGBASE + a for _, a in TOMS]

# 6 combos prontos de 4 tons (o proprio nome da variacao mostra os 4 tons do kit)
COMBOS = [
    ("Cl\u00e1ssicos",  ["Ribbon", "Toast", "Espresso", "Salty Tan"]),
    ("Doces",          ["Sweet Pea", "Jelly Bean", "Raspberry Jelly", "PBJ"]),
    ("Favoritos",      ["Toast", "Ribbon", "Raspberry Jelly", "Pretzel"]),
    ("Neutros",        ["Salty Tan", "Toast", "Espresso", "Pretzel"]),
    ("Vibrantes",      ["Raspberry Jelly", "Jelly Bean", "Sweet Pea", "Ribbon"]),
    ("Completo",       ["Ribbon", "Toast", "Raspberry Jelly", "Espresso"]),
]
combos = [{"nome": f"{nome}: " + " \u00b7 ".join(tons), "tons": tons} for nome, tons in COMBOS]
combos_txt = "".join(f"\u2022 {c['nome']}<br>" for c in combos).rstrip("<br>")

descricao = (
    "Kit com 4 unidades do Peptide Lip Tint da Rhode por um preco unico de kit. "
    "Cada unidade tem formula nutritiva que hidrata e repoe os labios, com acabamento glossy de alto brilho e leve cor. "
    "Escolha abaixo o combo de 4 tons que preferir. Os 9 tons disponiveis sao: " + tons_txt + "."
)
prod = {
    "name": "RHODE PEPTIDE LIP TINT - KIT 4 TONS",
    "brand": "Rhode", "marca_header": "RHODE", "secao": "COMBOS DISPON\u00cdVEIS",
    "color": "kit 4 tons", "price_brl": PRECO_KIT,
    "combo_mode": True, "variant_attr": "Combo",
    "combos": combos,
    "gallery": gallery, "imagens_por_url": True,
    "descricao": descricao,
    "caimento_material": [combos_txt.replace("<br>", " | ").replace("\u2022 ", ""),
                          "Cada kit = 4 unidades do Peptide Lip Tint", "9 tons no total: " + tons_txt,
                          "Produto 100% original Rhode (Hailey Bieber)", "Pronta entrega / importado"],
    "seo_title": "Rhode Peptide Lip Tint - Kit 4 Tons por R$931",
    "seo_description": "Kit com 4 Peptide Lip Tint da Rhode em combos prontos de tons. Original, importado, em ate 12x. Compre na Stivali.",
    "tags": ["rhode", "hailey bieber", "labios", "peptide lip tint", "kit", "mais vendidos"],
    "category_id": CAT, "weight": 0.4, "stock": 4,
}
json.dump([prod], open("/home/claude/nuvemshop-stock-sync/rhode_lip_tint.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(prod["name"], "|", len(combos), "combos | preco unico R$", PRECO_KIT, "| galeria", len(gallery), "fotos")
for c in combos:
    print("   -", c["nome"])
