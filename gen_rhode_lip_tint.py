# -*- coding: utf-8 -*-
"""RHODE PEPTIDE LIP TINT -> rhode_lip_tint.json (cat 41842392 Mais Vendidos).
1 anuncio: atributo Tom (9 cores, foto por cor) x Aroma (com/sem). EUR 26 -> R$489 unidade.
Promocao 'leve 4 por R$931' e criada a parte."""
import json
from decimal import Decimal
CAT=41842392
IMGBASE="https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur))*Decimal("6.5")+Decimal(320))
PR=preco(26)  # 489
# (tom, arquivo da foto, aromas disponiveis)
TOMS=[
 ("Sweet Pea","sweet-pea-main.png",["Com aroma"]),
 ("Jelly Bean","JB-square.png",["Com aroma"]),
 ("Ribbon","flatlay-square.png",["Com aroma","Sem aroma"]),
 ("Pretzel","pretzel-main_6426d8b6-d5d4-4180-9ec8-97c4b6672cad.png",["Com aroma"]),
 ("Toast","toast-flatlay-square.png",["Com aroma","Sem aroma"]),
 ("Salty Tan","mainimage-saltytan-SQ.png",["Com aroma","Sem aroma"]),
 ("Raspberry Jelly","flatlay-square-rasp.png",["Com aroma","Sem aroma"]),
 ("PBJ","PBJ-main.png",["Com aroma","Sem aroma"]),
 ("Espresso","esp-flatlay-square.png",["Com aroma","Sem aroma"]),
]
tons_txt=", ".join(t[0] for t in TOMS)
prod={
 "name":"RHODE PEPTIDE LIP TINT","brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
 "color":"9 tons","price_brl":PR,
 "variant_attr":"Tom","variant_attr2":"Aroma",
 "descricao":("Peptide Lip Tint da Rhode: formula nutritiva que hidrata e repoe os labios, com acabamento glossy de alto brilho e leve cor. Escolha o TOM e o AROMA (com ou sem). Tons disponiveis: "+tons_txt+". "
   "COMBO: leve 4 unidades por R$931 (preco de kit) - adicione 4 tons ao carrinho e o desconto e aplicado automaticamente."),
 "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","9 tons: "+tons_txt,"Disponivel com e sem aroma (selecione na opcao)","COMBO: leve 4 por R$931 - escolha os tons que quiser","Pronta entrega / importado"],
 "seo_title":"Rhode Peptide Lip Tint (9 tons) - leve 4 em combo",
 "seo_description":"Peptide Lip Tint da Rhode em 9 tons (com/sem aroma). Leve 4 por R$931. Original, importado, em ate 12x. Compre na Stivali.",
 "tags":["rhode","hailey bieber","labios","peptide lip tint","mais vendidos"],
 "sizes":["\u00danico"],"category_id":CAT,"weight":0.1,"stock":4,
 "color_variants":[{"cor":t,"price_brl":PR,"img":IMGBASE+a,"sizes":ar} for t,a,ar in TOMS],
}
json.dump([prod],open("/home/claude/nuvemshop-stock-sync/rhode_lip_tint.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
nv=sum(len(t[2]) for t in TOMS)
print(prod["name"],"|",len(TOMS),"tons |",nv,"variacoes (tom x aroma) | R$",PR,"unidade")
