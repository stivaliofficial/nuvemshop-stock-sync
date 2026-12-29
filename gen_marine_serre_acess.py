# -*- coding: utf-8 -*-
"""MARINE SERRE acessorios lote 3 (cat 42801353): luvas + cintos. So disponiveis.
Formula EUR*6.5+4877 final 7. Titulo MARCA+PECA EN maiusculo sem hifen. Desc PT 3a pessoa. Todas as fotos.
Luva tam letra; cintos tam em cm (75-95, universal, sem conversao)."""
import json
from decimal import Decimal
CAT=42801353
B="https://cdn.shopify.com/s/files/1/0563/8989/4284/files/"
def round7(x):
    n=int(round(x));off=(n-7)%10;low=n-off;high=low+10
    return float(low if (n-low)<=(high-n) else high)
def preco(eur): return round7(float(Decimal(str(eur))*Decimal("6.5")+Decimal(4877)))
def titulo(t): return ("MARINE SERRE "+t).upper().replace("-"," ").replace("  "," ").strip()
out=[]
def add(peca,color,eur,sizes,imgs,desc,bullets,seo_t,seo_d,weight):
    out.append({"name":titulo(peca),"brand":"Marine Serre","marca_header":"MARINE SERRE","secao":"DETALHES",
        "color":color,"price_brl":preco(eur),"images":imgs,"imagens_por_url":True,
        "descricao":desc,"caimento_material":bullets,"seo_title":seo_t[:70],"seo_description":seo_d[:160],
        "tags":["marine serre","acessorios","importado"],"sizes":sizes,"category_id":CAT,"weight":weight,"stock":1})

add("MOON LOGO SHORT LEATHER GLOVES","Black",350,["M"],
 [B+"UGL002A_RLEA0053_BK99_BLACK_df57566c-d343-42bd-870b-dbb25c38f219.png",B+"UGL002A_RLEA0053_BK99_L.jpg",B+"UGL002A_RLEA0053_BK99_1.jpg"],
 "Luvas curtas de couro da Marine Serre com o logo da lua em relevo e forro em trico de la.",
 ["Couro com logo da lua em relevo","Forro em trico de la","Modelo curto"],
 "Marine Serre Moon Logo Short Leather Gloves - Luvas","Luvas curtas de couro Marine Serre com logo da lua em relevo e forro de la. Original, importado, ate 12x na Stivali.",0.2)

add("MOON SMOOTH LEATHER BELT","Black / Gold",250,["75","80","85","90","95"],
 [B+"WLG001A_CLEA0004_BK99_1.png",B+"WLG001A_CLEA0004_BK99_2.jpg"],
 "Cinto Moon da Marine Serre em couro liso, com fivela de lua dourada de encaixe (pressao), logo MS gravado em relevo e forro 100% em couro de bezerro. Largura de 2,5 cm.",
 ["Couro liso","Fivela de lua dourada (de pressao)","Logo MS gravado em relevo","Forro 100% couro de bezerro - 2,5 cm de largura"],
 "Marine Serre Moon Smooth Leather Belt - Cinto","Cinto Marine Serre Moon em couro liso, fivela de lua dourada, logo MS em relevo, 2,5cm. Original, importado, ate 12x na Stivali.",0.4)

add("MS MOON BELT","Black / Silver",250,["75","80","85"],
 [B+"WLG001A_CLEA0004_BK94_BLACK_SILVER.png"],
 "Cinto MS Moon da Marine Serre em couro, com fivela de lua prateada de encaixe (pressao), forro 100% em couro de bezerro e largura de 2,5 cm.",
 ["Fivela de lua prateada (de pressao)","Forro 100% couro de bezerro","2,5 cm de largura"],
 "Marine Serre MS Moon Belt - Cinto","Cinto Marine Serre MS Moon em couro, fivela de lua prateada, forro em couro de bezerro, 2,5cm. Original, importado, ate 12x na Stivali.",0.4)

add("MS MOON PYTHON EFFECT LEATHER BELT","Yellow",280,["75","80","85","90","95"],
 [B+"asset-2026-06-11T154609.627.png",B+"WLG001A_CLEA0081_YE30_2_1775.jpg"],
 "Cinto MS Moon da Marine Serre em couro com efeito pele de piton, com fivela de lua prateada de encaixe (pressao) e forro 100% em couro de bezerro. Largura de 2,5 cm.",
 ["Couro com efeito pele de piton","Fivela de lua prateada (de pressao)","Forro 100% couro de bezerro - 2,5 cm de largura"],
 "Marine Serre MS Moon Python Effect Leather Belt","Cinto Marine Serre MS Moon em couro efeito piton amarelo, fivela de lua prateada, 2,5cm. Original, importado, ate 12x na Stivali.",0.4)

json.dump(out,open("/home/claude/nuvemshop-stock-sync/marine_serre_acess.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(out),"anuncios | cat",CAT)
for p in out: print("  R$",int(p["price_brl"]),"|",p["color"],"|",len(p["images"]),"fotos | tam:","/".join(p["sizes"]),"|",p["name"])
