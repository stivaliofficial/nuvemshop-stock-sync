# -*- coding: utf-8 -*-
"""CHROME HEARTS acessorios -> chrome_hearts_acc.json (cat 40576482). Fonte resellzonecesena.com.
Formula EUR x 6.5 + 6500 (termina em 7). Preco unico (Taglia unica). Titulo CHROME HEARTS+nome EN.
Desc fiel PT 3a pessoa. Tamanho Unico."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=40576482; ADD=6500
def preco7(eur):
    b=Decimal(str(eur))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"name":"Chrome Hearts Eyewear Midixathrill I Black Silver","cor":"Black/Silver","corpt":"preto e prata","eur":999,
  "imgs":["https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyewear-midixathrill-i-black-silver-resellzone-1.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyewear-midixathrill-i-black-silver-resellzone-2.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyewear-midixathrill-i-black-silver-resellzone-3.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyewear-midixathrill-i-black-silver-resellzone-4.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyewear-midixathrill-i-black-silver-resellzone-5.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyewear-midixathrill-i-black-silver-resellzone-6.jpg"],
  "mat":"Eyewear (oculos) Chrome Hearts, acabamento preto e prata",
  "tags":["chrome hearts","acessorios","oculos","masculino","black"],
  "desc":"Oculos (eyewear) da Chrome Hearts, modelo Midixathrill I, na combinacao preto e prata (black/silver). Peca original da Chrome Hearts, com a estetica gotica e o acabamento artesanal caracteristicos da marca."},
 {"name":"Chrome Hearts Eyechart Trucker Hat Black/White/Red","cor":"Black/White/Red","corpt":"preto, branco e vermelho","eur":1985,
  "imgs":["https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyechart-trucker-hat-black-white-red-resellzone.jpg"],
  "mat":"Frente estruturada + traseira em mesh (tela); patch Eyechart bordado",
  "tags":["chrome hearts","acessorios","bones","masculino","black"],
  "desc":"Trucker hat (bone de tela) da Chrome Hearts, modelo Eyechart, na combinacao preto/branco/vermelho, uma das variacoes mais marcantes da linha trucker da marca. Traz o iconico Eyechart Patch em estilo tipografico gotico, com painel frontal branco estruturado que mantem o formato e a presenca, e traseira em mesh (tela) preta que garante respirabilidade, leveza e conforto. O patch Eyechart e bordado em preto e vermelho com acabamento impecavel. Confeccionado com materiais premium."},
 {"name":"Chrome Hearts Eyechart Trucker Hat Blue/White/Red","cor":"Blue/White/Red","corpt":"azul, branco e vermelho","eur":1315,
  "imgs":["https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyechart-trucker-hat-blue-white-red-resellzone.jpg","https://cdn.shopify.com/s/files/1/0605/5323/2641/files/chrome-hearts-eyechart-trucker-hat-blue-white-red-resellzone-1.jpg"],
  "mat":"Frente estruturada + traseira em mesh (tela); patch Eyechart bordado",
  "tags":["chrome hearts","acessorios","bones","masculino","blue"],
  "desc":"Trucker hat (bone de tela) da Chrome Hearts, modelo Eyechart, na combinacao azul/branco/vermelho, uma das variacoes mais marcantes da linha trucker da marca. Traz o iconico Eyechart Patch que reinterpreta a estetica tipografica da Chrome Hearts, com painel frontal rigido que mantem a estrutura e a presenca, e traseira em mesh respiravel que garante leveza e conforto. Confeccionado com materiais premium."},
]
out=[]
for p in P:
    nome=p["name"].upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}","Tamanho unico","Peca original Chrome Hearts, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']}"[:70]
    seo_d=(f"{p['name']} ({p['corpt']}), original e importado. Em ate 12x no cartao. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Chrome Hearts","marca_header":"CHROME HEARTS","secao":"CAIMENTO & MATERIAL",
      "images":p["imgs"],"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":p["tags"],
      "sizes":["\u00danico"],"category_id":CAT,"weight":0.3,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/chrome_hearts_acc.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
