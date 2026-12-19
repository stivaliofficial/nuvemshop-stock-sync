# -*- coding: utf-8 -*-
"""RHODE POCKET BLUSH -> rhode_pocket_blush.json (cat 42699662 Novidades).
1 ANUNCIO com as 13 cores como opcoes; cada cor mostra sua propria foto (igual ao site Rhode).
Usa o fluxo color_variants do importador. Preco EUR 33 x6.5+320 = R$534,5 cada."""
import json
from decimal import Decimal
CAT=42699662
IMGBASE="https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur))*Decimal("6.5")+Decimal(320))
PRECO=preco(33)
# tom display -> arquivo da foto principal (frasco na cor)
SHADES=[
 ("Piggy","mainimage-SQ-piggy.png"),
 ("Sprinkle","mainimage-SQ-sprinkle.png"),
 ("Juice Box","mainimage-SQ-juicebox.png"),
 ("Spicy Marg","mainimage-SQ-spicymarg.png"),
 ("Freckle","mainimage-SQ-freckle.png"),
 ("Tan Line","tanline-main_e79dd56e-2264-4542-8247-40e659c3825b.png"),
 ("Teacup","teacup-main.png"),
 ("Sleepy Girl","mainimage-SQ-sleepygirl.png"),
 ("Toasted Teddy","mainimage-SQ-toastedteddy.png"),
 ("Sun Soak","sunsoak-main_638a05cf-9dec-427c-a9b8-41d045843762.png"),
 ("Plum","plum-main.png"),
 ("Date Cake","datecake-main.png"),
 ("Candy Apple","candy-apple-main.png"),
]
cvs=[{"cor":nome,"price_brl":PRECO,"img":IMGBASE+arq,"sizes":["\u00danico"]} for nome,arq in SHADES]
prod={
 "name":"RHODE POCKET BLUSH",
 "brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
 "color":f"{len(SHADES)} cores","price_brl":PRECO,
 "descricao":"Blush em creme de bolso da Rhode, disponivel em 13 tons. Desperta bochechas e labios com um rubor acetinado e difuso, de longa duracao. Formula leve que hidrata a pele, deixando as bochechas macias e com acabamento luminoso, sem efeito oleoso. Escolha o seu tom na opcao de cor.",
 "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","13 tons disponiveis - selecione a cor desejada","Pronta entrega / importado"],
 "seo_title":"Rhode Pocket Blush (13 tons)",
 "seo_description":"Pocket Blush da Rhode (Hailey Bieber) em 13 tons. Blush em creme original, importado, em ate 12x no cartao. Compre na Stivali.",
 "tags":["rhode","hailey bieber","blush","pocket blush","novidades"],
 "sizes":["\u00danico"],"category_id":CAT,"weight":0.15,"stock":2,
 "color_variants":cvs,
}
json.dump([prod],open("/home/claude/nuvemshop-stock-sync/rhode_pocket_blush.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerado 1 produto |",len(cvs),"cores | R$",PRECO,"cada")
for c in cvs: print("  -",c["cor"],"->",c["img"].split('/')[-1])
