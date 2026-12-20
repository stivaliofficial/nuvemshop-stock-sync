# -*- coding: utf-8 -*-
"""RHODE Peptide Present (10 aromas) + Peptide Lip Shape (14 tons) -> rhode_present_lipshape.json
1 ANUNCIO por familia, cada opcao com sua foto (fluxo color_variants). cat 42699662 Novidades."""
import json
from decimal import Decimal
CAT=42699662
IMGBASE="https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur))*Decimal("6.5")+Decimal(320))

PRESENT=[  # (aroma display, arquivo)
 ("Lemontini","peptide-present-lemontini-main.png"),
 ("Sweet Pea","peptide-present-sweetpea-main.png"),
 ("Jelly Bean","peptide-present-jellybean-main.png"),
 ("Pretzel","peptide-present-pretzel-main.png"),
 ("Salty Tan","peptide-present-saltytan-main.png"),
 ("Cinnamon Roll","peptide-present-cinnamon-roll-main.png"),
 ("PBJ","peptide-present-pbj-main.png"),
 ("Espresso","peptide-present-espresso-main.png"),
 ("Passionfruit Jelly","peptide-present-passion-fruit-main.png"),
 ("Rhode Vanilla","peptide-present-vanilla-main.png"),
]
LIPSHAPE=[  # (tom display, arquivo)
 ("Lift","lift-pls-main-png-sq.png"),
 ("Push","push-main.png"),
 ("Press","PRESS-pls-main-png-sq.png"),
 ("Bend","BEND-pls-main-png-sq.png"),
 ("Squeeze","squeeze-main.png"),
 ("Lunge","LUNGE-pls-main-png-sq.png"),
 ("Twist","TWIST-pls-main-png-sq.png"),
 ("Balance","BALANCE-pls-main-png-sq.png"),
 ("Lean","LEAN-pls-main-png-sq.png"),
 ("Jump","jump-main.png"),
 ("Stretch","STRETCH-pls-main-png-sq.png"),
 ("Flex","FLEX-pls-main-png-sq.png"),
 ("Spin","spin-pls-main-png-sq.png"),
 ("Move","MOVE-pls-main-png-sq.png"),
]
PRESENT_PRECO=preco(16)   # 424.0
SHAPE_PRECO=preco(32)     # 528.0

present={
 "name":"RHODE PEPTIDE PRESENT","brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
 "color":f"{len(PRESENT)} aromas","price_brl":PRESENT_PRECO,
 "descricao":"Mini edicao limitada da Rhode (ornamento com laco para pendurar), disponivel em 10 aromas: Peptide Lip Tint ou Treatment com formula premiada que derrete nos labios com acabamento hidratado e glossy. Escolha o aroma na opcao.",
 "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","10 aromas disponiveis - selecione na opcao","Pronta entrega / importado"],
 "seo_title":"Rhode Peptide Present (10 aromas)",
 "seo_description":"Peptide Present da Rhode (Hailey Bieber) em 10 aromas. Mini lip tint/treatment original, importado, em ate 12x. Compre na Stivali.",
 "tags":["rhode","hailey bieber","labios","peptide present","novidades"],
 "sizes":["\u00danico"],"category_id":CAT,"weight":0.1,"stock":2,
 "color_variants":[{"cor":nome,"price_brl":PRESENT_PRECO,"img":IMGBASE+arq,"sizes":["\u00danico"]} for nome,arq in PRESENT],
}
lipshape={
 "name":"RHODE PEPTIDE LIP SHAPE","brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
 "color":f"{len(LIPSHAPE)} tons","price_brl":SHAPE_PRECO,
 "descricao":"Peptide Lip Shape da Rhode, disponivel em 14 tons, que combina cor soft-focus e skincare de alta performance para dar dimensao aos labios. Mais cremoso e uniforme que um lapis labial, cria efeito contornado e realca visivelmente os labios. Escolha o tom na opcao.",
 "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","14 tons disponiveis - selecione na opcao","Pronta entrega / importado"],
 "seo_title":"Rhode Peptide Lip Shape (14 tons)",
 "seo_description":"Peptide Lip Shape da Rhode (Hailey Bieber) em 14 tons. Cor + skincare, original e importado, em ate 12x. Compre na Stivali.",
 "tags":["rhode","hailey bieber","labios","peptide lip shape","novidades"],
 "sizes":["\u00danico"],"category_id":CAT,"weight":0.1,"stock":2,
 "color_variants":[{"cor":nome,"price_brl":SHAPE_PRECO,"img":IMGBASE+arq,"sizes":["\u00danico"]} for nome,arq in LIPSHAPE],
}
out=[present,lipshape]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/rhode_present_lipshape.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for x in out: print(x["name"],"|",len(x["color_variants"]),"opcoes | R$",x["price_brl"],"cada")
