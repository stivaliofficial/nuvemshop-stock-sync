# -*- coding: utf-8 -*-
"""MARINE SERRE joias - lote 2 (cat 42801353). Brincos e colares. So disponiveis (2 esgotados pulados).
Formula EUR*6.5+4877 final 7. Titulo MARCA+PECA maiusculo sem hifen. Desc PT 3a pessoa. Todas as fotos. Tam unico."""
import json
from decimal import Decimal
CAT = 42801353
B="https://cdn.shopify.com/s/files/1/0563/8989/4284/files/"
def round7(x):
    n=int(round(x));off=(n-7)%10;low=n-off;high=low+10
    return float(low if (n-low)<=(high-n) else high)
def preco(eur): return round7(float(Decimal(str(eur))*Decimal("6.5")+Decimal(4877)))
def titulo(t): return ("MARINE SERRE "+t).upper().replace("-"," ").replace("  "," ").strip()
out=[]
def add(peca,color,eur,imgs,desc,bullets,seo_t,seo_d):
    out.append({"name":titulo(peca),"brand":"Marine Serre","marca_header":"MARINE SERRE","secao":"DETALHES",
        "color":color,"price_brl":preco(eur),"images":imgs,"imagens_por_url":True,
        "descricao":desc,"caimento_material":bullets,"seo_title":seo_t[:70],"seo_description":seo_d[:160],
        "tags":["marine serre","joias","acessorios","importado"],
        "sizes":["\u00danico"],"category_id":CAT,"weight":0.2,"stock":1})

add("BLUE STONE OCTAGON MOON PENDANTS","Light Sapphire",400,
 [B+"UEA032A_RMET0009_BL61_P.jpg",B+"UEA032A_RMET0009_BL61_2.jpg"],
 "Brincos pendentes da Marine Serre com pedra octogonal azul e lua banhada a ouro. Composicao em latao e cristal, com fechamento tipo pino (stud).",
 ["Pedra octogonal azul + lua banhada a ouro","Composicao: latao e cristal","Fechamento tipo pino (stud)"],
 "Marine Serre Blue Stone Octagon Moon Pendants - Brincos","Brincos Marine Serre com pedra octogonal azul e lua banhada a ouro. Original, importado, ate 12x na Stivali.")

add("UPCYCLED GOLD PLATED MOON MAXI PENDANT","Light Sapphire",370,
 [B+"UEA031A_RMET0009_BL61_P.jpg",B+"UEA031A_RMET0009_BL61_2.jpg"],
 "Brincos pendentes maxi da Marine Serre com lua banhada a ouro e silhueta statement. Composicao em latao e cristal, com fechamento clip-on.",
 ["Lua maxi banhada a ouro","Silhueta statement","Composicao: latao e cristal","Fechamento clip-on"],
 "Marine Serre Upcycled Gold Plated Moon Maxi Pendant","Brincos maxi Marine Serre com lua banhada a ouro, silhueta statement. Original, importado, ate 12x na Stivali.")

add("UPCYCLED REGENERATED BLUE TEARDROP MOON PENDANTS","Light Sapphire",370,
 [B+"UEA040A_RMET0009_BL61_P.jpg"],
 "Brincos pendentes upcycled da Marine Serre com pedras azuis em formato de gota (teardrop) e lua banhada a ouro. Composicao em latao e cristal.",
 ["Pedras azuis em formato de gota","Lua banhada a ouro","Composicao: latao e cristal","Peca upcycled"],
 "Marine Serre Upcycled Blue Teardrop Moon Pendants","Brincos upcycled Marine Serre com gotas azuis e lua banhada a ouro. Original, importado, ate 12x na Stivali.")

add("BLACK ENAMEL WAVE MOON PENDANTS","Black / Gold",400,
 [B+"UEA044A_RMET0006_BK93_P.jpg",B+"UEA044A_RMET0006_BK93_2.jpg"],
 "Brincos pendentes da Marine Serre em formato de onda com esmalte preto e lua banhada a ouro. Composicao em latao, cristal e esmalte.",
 ["Formato de onda em esmalte preto","Lua banhada a ouro","Composicao: latao, cristal e esmalte"],
 "Marine Serre Black Enamel Wave Moon Pendants - Brincos","Brincos Marine Serre em onda com esmalte preto e lua banhada a ouro. Original, importado, ate 12x na Stivali.")

add("UPCYCLED RHINESTONE SILVER PLATED MOON BRAIDED CHAIN","Crystal",440,
 [B+"UNE027A_RMET0009_CR00_P.jpg"],
 "Colar de corrente trancada da Marine Serre com detalhes em strass e lua banhada a ouro. Composicao em latao e cristal, 41 cm. Peca unica (one-of-a-kind).",
 ["Corrente trancada com strass","Lua banhada a ouro","Composicao: latao e cristal - 41 cm","Peca unica (one-of-a-kind)"],
 "Marine Serre Upcycled Rhinestone Moon Braided Chain","Colar Marine Serre de corrente trancada com strass e lua banhada a ouro, 41cm. Original, importado, ate 12x na Stivali.")

add("UPCYCLED REGENERATED TWO-TONE SHELL MOON PENDANTS","Shiny Silver",335,
 [B+"UEA047A_RMET0002_MT11_P.jpg"],
 "Brincos pendentes upcycled da Marine Serre com design de concha em dois tons (two-tone) e lua banhada a prata. Composicao em latao, com fechamento clip-on. Peca unica.",
 ["Concha em dois tons (two-tone)","Lua banhada a prata","Composicao: latao - fechamento clip-on","Peca unica (upcycled)"],
 "Marine Serre Upcycled Two Tone Shell Moon Pendants","Brincos upcycled Marine Serre com concha two-tone e lua banhada a prata. Original, importado, ate 12x na Stivali.")

add("UPCYCLED REGENERATED CURB CHAIN MOON NECKLACE","Crystal",440,
 [B+"UNE028A_RMET0009_CR00_P.jpg",B+"UNE028A_RMET0009_CR00_2.jpg"],
 "Colar de corrente curb (grumet) upcycled da Marine Serre com lua banhada a ouro. Composicao em latao e cristal, 44 cm. Peca unica (one-of-a-kind).",
 ["Corrente curb (grumet)","Lua banhada a ouro","Composicao: latao e cristal - 44 cm","Peca unica (one-of-a-kind)"],
 "Marine Serre Upcycled Curb Chain Moon Necklace - Colar","Colar Marine Serre de corrente curb com lua banhada a ouro, 44cm, peca unica. Original, importado, ate 12x na Stivali.")

json.dump(out,open("/home/claude/nuvemshop-stock-sync/marine_serre_joias.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(out),"anuncios | cat",CAT)
for p in out: print("  R$",int(p["price_brl"]),"|",p["color"],"|",len(p["images"]),"fotos |",p["name"])
