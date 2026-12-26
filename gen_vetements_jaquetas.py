# -*- coding: utf-8 -*-
"""VETEMENTS jaquetas -> vetements_jaquetas.json (cat 39684584). Fonte: SSENSE (en-es).
Formula EUR x 6.5 + 6477 (termina em 7). Preco = valor em EURO exibido na pagina (NAO o do JSON-LD).
Titulo VETEMENTS + nome EN maiusculo. Desc fiel PT 3a pessoa. Letras -> BR. So tamanhos em estoque."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=39684584; ADD=6477
BASE="https://img.ssensemedia.com/images/"
LET={"XXS":"PPP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","2XL":"2GG","XXL":"2GG"}
def preco7(eur):
    b=Decimal(str(eur))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
def imgs(code,slug,n):
    return [f"{BASE}{code}_{i}/{slug}.jpg" for i in range(1,n+1)]
P=[
 {"name":"Black Moto Leather Jacket","cor":"Black","corpt":"preto","eur":5790,"sz":["M"],"code":"271669M181000","slug":"vetements-black-moto-leather-jacket","nimg":4,"w":2.2,
  "mat":"Couro de vitelo granulado (calfskin), forro de viscose",
  "desc":"Jaqueta de couro de vitelo granulado (calfskin) da Vetements, com construcao em paineis, gola alta, fechamento de ziper, aba de velcro com patch de logo no peito, tira de ajuste nas costuras laterais, detalhe acolchoado e aplique de logo nas mangas, painel de expansao com ziper nos punhos e forro de cetim totalmente matelasse. Composicao: 100% couro de vitelo, enchimento 100% poliester, forro 100% viscose. Produzida na Italia."},
 {"name":"Black Tailored Leather Jacket","cor":"Black","corpt":"preto","eur":4890,"sz":["M"],"code":"271669M181001","slug":"vetements-black-tailored-leather-jacket","nimg":3,"w":2.2,
  "mat":"Couro de cordeiro granulado (lambskin), forro de viscose",
  "desc":"Jaqueta de couro de cordeiro granulado (lambskin) da Vetements, com lapela entalhada, fechamento de botoes, bolso besom no peito, bolsos com aba na cintura, ombros estruturados, barra viva nos punhos (surgeon's cuff), duas fendas na barra traseira, bolsos besom internos e forro de cetim com logo tecido. Composicao: 100% couro de cordeiro, forro 100% viscose. Produzida na Italia."},
 {"name":"Green 'Polizei' Bomber Jacket","cor":"Green","corpt":"verde-caqui","eur":2190,"sz":["M","L","XL"],"code":"271669M175003","slug":"vetements-green-polizei-bomber-jacket","nimg":3,"w":1.4,
  "mat":"Nylon acetinado com enchimento termico, forro de nylon",
  "desc":"Jaqueta bomber de nylon acetinado com enchimento termico da Vetements, com gola, barra e punhos em rib (canelado), fechamento de ziper, texto estampado no peito e nas costas, bolsos com aba na cintura, bolso com ziper e porta-canetas na manga, etiquetas de logo removiveis na manga, bolso besom interno e forro de cetim. Cor do fabricante: verde-caqui. Composicao: corpo 100% nylon, acabamento 88% acrilico/11% poliester/1% elastano, enchimento 100% poliester, forro 100% nylon. Produzida na China."},
 {"name":"Red & Beige Harrington Reversible Jacket","cor":"Red & Beige","corpt":"xadrez bege e vermelho","eur":2290,"sz":["M","L"],"code":"271669M180000","slug":"vetements-red-and-beige-harrington-reversible-jacket","nimg":3,"w":1.4,
  "mat":"Popeline de algodao (reversivel; reverso em sarja bege)",
  "desc":"Jaqueta reversivel em popeline de algodao da Vetements, com o lado reverso em sarja bege. Apresenta padrao xadrez por toda a peca, gola alta, fechamento de ziper, bolsos com ziper no peito, bolsos embutidos na cintura, barra e punhos em rib, patch de logo na gola traseira, logo bordado no peito interno, bolsos com aba internos e forro completo. Cor do fabricante: xadrez bege/vermelho. Produzida na Italia."},
 {"name":"Tan Corduroy Bomber Jacket","cor":"Tan","corpt":"bege","eur":2590,"sz":["M","L"],"code":"271669M175000","slug":"vetements-tan-corduroy-bomber-jacket","nimg":3,"w":1.4,
  "mat":"Veludo cotele de mistura de algodao",
  "desc":"Jaqueta bomber acolchoada em veludo cotele de mistura de algodao da Vetements, com gola esporte, fechamento de ziper, bolso besom no peito, bolsos besom na cintura e barra e punhos elastizados. Cor do fabricante: bege. Produzida na Italia."},
 {"name":"Gray Camo Bomber Jacket","cor":"Gray","corpt":"camuflado cinza e branco","eur":2390,"sz":["M","L"],"code":"271669M175001","slug":"vetements-gray-camo-bomber-jacket","nimg":3,"w":1.4,
  "mat":"Lona de algodao com enchimento termico",
  "desc":"Jaqueta bomber de lona de algodao com enchimento termico da Vetements, com padrao camuflado por toda a peca, gola, barra e punhos em rib, fechamento de ziper, bolsos com aba na cintura, ombros caidos, bolso com ziper e porta-canetas na manga, etiquetas de logo removiveis no bolso da manga e forro completo. Cor do fabricante: camuflado cinza/branco. Produzida na China."},
]
out=[]
for p in P:
    br=[LET.get(s,s) for s in p["sz"]]
    nota=f"Numeracao em letras {', '.join(br)} (equivale ao padrao internacional {', '.join(p['sz'])})"
    nome=f"VETEMENTS {p['name']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", nota, "Peca original Vetements, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} Vetements"[:70]
    seo_d=(f"Jaqueta Vetements {p['name']} ({p['corpt']}), original e importada. Em ate 12x no cartao. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"VETEMENTS","marca_header":"VETEMENTS","secao":"CAIMENTO & MATERIAL",
      "images":imgs(p["code"],p["slug"],p["nimg"]),"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["vetements","jaquetas","masculino",p["cor"].lower()],
      "sizes":br,"category_id":CAT,"weight":p["w"],"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/vetements_jaquetas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
