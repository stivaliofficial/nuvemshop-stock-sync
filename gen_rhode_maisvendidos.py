# -*- coding: utf-8 -*-
"""RHODE Mais Vendidos consolidados -> rhode_maisvendidos.json (cat 41842392).
1) RHODE PEPTIDE LIP TREATMENT - 5 aromas (color_variants, atributo Cor)
2) RHODE PINEAPPLE REFRESH CLEANSER - 2 tamanhos (color_variants, single_attr Tamanho)
3) RHODE THE PEPTIDE LIP TINT SET - kit escolha-4 (1 produto; opcoes listadas na descricao)"""
import json
from decimal import Decimal
CAT=41842392  # Mais Vendidos
IMGBASE="https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur))*Decimal("6.5")+Decimal(320))

# 1) LIP TREATMENT - 5 aromas
TREAT=[
 ("Strawberry Glaze","strawberry-main.png"),
 ("Rhode Vanilla","vanilla-plt-main.png"),
 ("Salted Caramel","main-png-2000x2000_saltedcaramel_5df90d2c-bf13-4be3-b218-f04a58421574.png"),
 ("Unscented","main-png-2000x2000_unscented.png"),
 ("Watermelon Slice","main-png-2000x2000_watermelon_cc3c028b-5e97-40c7-aa0e-e6b10a808fd3.png"),
]
TREAT_PR=preco(26)  # 489
lip_treat={
 "name":"RHODE PEPTIDE LIP TREATMENT","brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
 "color":"5 aromas","price_brl":TREAT_PR,
 "descricao":"Peptide Lip Treatment da Rhode, disponivel em 5 aromas. Formula nutritiva que hidrata e repoe os labios com acabamento glossy de alto brilho. Tamanho: 10ml / .3 fl oz. Colecao completa na formula aprimorada, com toque suave e duradouro. Escolha o aroma na opcao.",
 "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","5 aromas disponiveis - selecione na opcao","Pronta entrega / importado"],
 "seo_title":"Rhode Peptide Lip Treatment (5 aromas)",
 "seo_description":"Peptide Lip Treatment da Rhode (Hailey Bieber) em 5 aromas. Tratamento labial original, importado, em ate 12x. Compre na Stivali.",
 "tags":["rhode","hailey bieber","labios","peptide lip treatment","mais vendidos"],
 "sizes":["\u00danico"],"category_id":CAT,"weight":0.1,"stock":2,
 "color_variants":[{"cor":n,"price_brl":TREAT_PR,"img":IMGBASE+a,"sizes":["\u00danico"]} for n,a in TREAT],
}

# 2) PINEAPPLE REFRESH CLEANSER - 2 tamanhos (atributo Tamanho, foto por tamanho)
cleanser={
 "name":"RHODE PINEAPPLE REFRESH CLEANSER","brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
 "color":"2 tamanhos","price_brl":preco(23),
 "descricao":"Primeiro passo da rotina Rhode. A Pineapple Refresh e um cleanser diario balm-to-lather que remove protetor solar e maquiagem, deixando a pele limpa, macia e hidratada depois do enxague. Tensoativos suaves que nao agridem a barreira de umidade da pele. Escolha o tamanho na opcao.",
 "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","2 tamanhos: Big (5 oz) e Little (1.35 oz)","Pronta entrega / importado"],
 "seo_title":"Rhode Pineapple Refresh Cleanser",
 "seo_description":"Pineapple Refresh Cleanser da Rhode (Hailey Bieber), nos tamanhos Big e Little. Original, importado, em ate 12x. Compre na Stivali.",
 "tags":["rhode","hailey bieber","skincare","cleanser","mais vendidos"],
 "sizes":["\u00danico"],"category_id":CAT,"weight":0.3,"stock":2,
 "variant_attr":"Tamanho","single_attr":True,
 "color_variants":[
   {"cor":"Big (5 oz)","price_brl":preco(39),"img":IMGBASE+"cleanser-main-png-2000x2000-revision.png"},
   {"cor":"Little (1.35 oz)","price_brl":preco(23),"img":IMGBASE+"little-cleanser-png-2000x2000_8c69f94e-33c2-4d51-b280-c7ea7fe1dc88.png"},
 ],
}

# 3) THE PEPTIDE LIP TINT SET - escolha 4 (1 SKU; Nuvemshop nao faz multi-selecao de 4)
tint_set={
 "name":"RHODE THE PEPTIDE LIP TINT SET","brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
 "color":"\u00danico","price_brl":preco(94),
 "descricao":"Monte o seu set da Rhode com 4 Peptide Lip Tints a sua escolha. Formula nutritiva que hidrata e repoe os labios, com acabamento glossy de alto brilho e leve cor. Voce ESCOLHE 4 TONS entre: Sweet Pea, Jelly Bean, Ribbon, Pretzel, Toast, Salty Tan, Raspberry Jelly, PBJ e Espresso (cada um disponivel com ou sem aroma). Informe os 4 tons escolhidos nas observacoes do pedido ao finalizar a compra.",
 "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","KIT: escolha 4 tons de Peptide Lip Tint","Tons: Sweet Pea, Jelly Bean, Ribbon, Pretzel, Toast, Salty Tan, Raspberry Jelly, PBJ, Espresso (com/sem aroma)","Informe os 4 tons nas observacoes do pedido","Pronta entrega / importado"],
 "seo_title":"Rhode The Peptide Lip Tint Set (escolha 4 tons)",
 "seo_description":"Set da Rhode: escolha 4 Peptide Lip Tints entre 9 tons. Original, importado, em ate 12x. Compre na Stivali.",
 "tags":["rhode","hailey bieber","labios","kit","mais vendidos"],
 "sizes":["\u00danico"],"category_id":CAT,"weight":0.3,"stock":2,"color":"\u00danico",
 "images":[IMGBASE+a for a in ["quad-tplt-main.png","tint-set-hero1-mobile_c48b5fea-7890-4537-af8b-259eea708ffa.jpg","tint-set-hero2-mobile_47c1c630-3681-4c28-a991-4c143f790fbb.jpg","tint-set-hero4-mobile_a1367262-ef4c-4adf-9ba6-97bce3ebb261.jpg"]],
 "imagens_por_url":True,
}

out=[lip_treat,cleanser,tint_set]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/rhode_maisvendidos.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for x in out:
    if x.get("color_variants"):
        print(x["name"],"|",len(x["color_variants"]),"opcoes ("+x.get("variant_attr","Cor")+") | R$", [round(c["price_brl"]) for c in x["color_variants"]])
    else:
        print(x["name"],"| kit 1 SKU | R$",x["price_brl"])
