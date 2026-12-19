# -*- coding: utf-8 -*-
"""CHROME HEARTS moletons -> chrome_hearts.json (cat 40559081). Fonte resellzonecesena.com.
Formula EUR x 6.5 + 6500 (termina em 7). PRECO POR TAMANHO (resell varia por tamanho).
Titulo CHROME HEARTS + nome EN. Desc fiel PT 3a pessoa. Letras S/M/L/XL -> P/M/G/GG. Todos os tamanhos."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=40559081; ADD=6500
LET={"XS":"PP","S":"P","M":"M","L":"G","XL":"GG","2XL":"2GG","XXL":"2GG"}
def preco7(eur):
    b=Decimal(str(eur))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"name":"Chrome Hearts Boost L/S T-Shirt Black","cor":"Black","corpt":"preto",
  "imgs":["https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-boost-l-s-t-shirt-black-resellzone.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-boost-l-s-t-shirt-black-resellzone-1.jpg"],
  "pr":{"S":12395,"M":1265,"L":2265,"XL":8205},
  "desc":"Camiseta de manga longa Boost da Chrome Hearts, na cor preta, em algodao premium de alta gramatura, com estrutura firme, caimento confortavel e acabamento de altissima qualidade. Traz o grafismo 'Boost' caracteristico da marca, impresso com tintas espessas e duraveis que mantem relevo, nitidez e profundidade mesmo apos muitas lavagens, com a estetica gotica tipica da Chrome Hearts."},
 {"name":"Chrome Hearts Boost L/S T-Shirt White","cor":"White","corpt":"branco",
  "imgs":["https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-boost-l-s-t-shirt-white-resellzone.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-boost-l-s-t-shirt-white-resellzone-1.jpg"],
  "pr":{"S":2705,"M":1595,"L":1349},
  "desc":"Camiseta de manga longa Boost da Chrome Hearts, na cor branca, em algodao premium de alta gramatura, com estrutura firme e caimento confortavel. Traz o grafismo 'Boost' tipico da marca, impresso com tintas espessas e duraveis, unindo a estetica gotica da Chrome Hearts a versatilidade do branco."},
 {"name":"Chrome Hearts Vertical Logo Hoodie White","cor":"White","corpt":"branco",
  "imgs":["https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-vertical-logo-hoodie-white-resellzone.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-vertical-logo-hoodie-white-resellzone-1.jpg"],
  "pr":{"S":1615,"M":1375,"L":2495,"XL":2275},
  "desc":"Moletom com capuz da Chrome Hearts, na cor branca, em algodao premium de alta gramatura, com estrutura firme e otimo caimento. Destaca-se pelo iconico 'Vertical Logo' impresso na lateral/manga (conforme o release), elemento que confere a estetica gotica e instantaneamente reconhecivel da marca."},
 {"name":"Chrome Hearts Pink Horseshoe Floral Sleeve Pullover Hoodie White","cor":"White","corpt":"branco",
  "imgs":["https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-pink-horseshoe-floral-sleeve-pullover-hoodie-white-resellzone.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-pink-horseshoe-floral-sleeve-pullover-hoodie-white-resellzone-1.jpg"],
  "pr":{"S":4609,"M":7549,"L":6479,"XL":6115},
  "desc":"Moletom pullover com capuz da Chrome Hearts, na cor branca, em algodao premium de alta gramatura, com estrutura solida e alta qualidade percebida. Apresenta o celebre logo Horseshoe em tom rosa, aplicado com estampa espessa e duravel, e as iconicas Cruzes Florais (Floral Crosses) ao longo das mangas, um dos elementos mais desejados da marca."},
]
out=[]
for p in P:
    br_sizes=[LET[s] for s in p["pr"].keys()]
    prices_by_size={LET[s]:float(preco7(p["pr"][s])) for s in p["pr"]}
    nome=p["name"].upper()
    minp=min(prices_by_size.values())
    bullets=["Material: Algodao premium de alta gramatura (heavyweight)",
             "Numeracao em letras "+", ".join(br_sizes)+" (equivale a "+", ".join(p["pr"].keys())+")",
             "Preco varia conforme o tamanho (disponibilidade de resell)",
             "Peca original Chrome Hearts, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']}"[:70]
    seo_d=(f"{p['name']} ({p['corpt']}), original e importado. Em ate 12x no cartao. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Chrome Hearts","marca_header":"CHROME HEARTS","secao":"CAIMENTO & MATERIAL",
      "images":p["imgs"],"color":p["cor"],
      "price_brl":float(minp),"prices_by_size":prices_by_size,
      "descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["chrome hearts","moletons","masculino",p["cor"].lower()],
      "sizes":br_sizes,"category_id":CAT,"weight":0.8,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/chrome_hearts.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out:
    ps=" ".join(f"{k}=R${int(v)}" for k,v in x["prices_by_size"].items())
    print(x["name"][:45],"|",x["sizes"],"|",len(x["images"]),"fotos")
    print("    precos:",ps)
