# -*- coding: utf-8 -*-
"""RHODE holiday-shop -> rhode_holiday.json (cat 42699662 NOVIDADES). Fonte rhodeskin.com/en-es.
Formula RHODE: EUR x 6.5 + 320 (NAO termina em 7; termina em .0/.5). Fotos via shopify_url (importador baixa .json).
Titulo RHODE + nome. Desc fiel PT 3a pessoa. Multi-tamanho (big/little) usa prices_by_size."""
import json
from decimal import Decimal
CAT=42699662
BASEURL="https://www.rhodeskin.com/en-es/products/"
def preco(eur):
    return float(Decimal(str(eur))*Decimal("6.5")+Decimal(320))
IPHONES=["iPhone 17 Pro","iPhone 17 Pro Max","iPhone 16 Pro","iPhone 16 Pro Max","iPhone 15","iPhone 15 Pro","iPhone 15 Pro Max","iPhone 14","iPhone 14 Pro","iPhone 14 Pro Max","iPhone 13","iPhone 13 Pro","iPhone 13 Pro Max"]
GM=["Big (4.2 oz)","Little (1.7 oz)"]; BB=["Big (3.4 oz)","Little (1.35 oz)"]; GMI=["Big (2.7 oz)","Little (1.0 oz)"]
P=[
 {"h":"the-winter-skin-set","name":"RHODE THE WINTER SKIN SET","cor":"\u00danico","eur":112,"w":0.4,"tags":["rhode","hailey bieber","skincare","kit","novidades"],
  "desc":"Set de inverno edicao limitada da Rhode, numa caixa-presente, que reune cinco essenciais diarios de skincare para hidratacao, suporte da barreira e glow. Inclui 5 minis da marca (como Caffeine Reset), ideais para levar na bagagem de mao ou deixar na prateleira para uma rotina de inverno sem esforco."},
 {"h":"the-peptide-present-set","name":"RHODE THE PEPTIDE PRESENT SET","cor":"\u00danico","eur":62,"w":0.3,"tags":["rhode","hailey bieber","labios","kit","novidades"],
  "desc":"Set edicao limitada da Rhode com quatro versoes mini dos labios mais amados da marca, cada uma embrulhada em caixa-ornamento com laco para pendurar: Peptide Lip Tint ou Treatment com aroma. Formula premiada que derrete nos labios com acabamento hidratado e glossy."},
 {"h":"pocket-blush-toasted-teddy","name":"RHODE POCKET BLUSH TOASTED TEDDY","cor":"Toasted Teddy","eur":33,"w":0.15,"tags":["rhode","hailey bieber","blush","toasted teddy","novidades"],
  "desc":"Blush em creme de bolso da Rhode, no tom Toasted Teddy. Desperta bochechas e labios com um rubor acetinado e difuso, de longa duracao. Formula leve que hidrata a pele, deixando as bochechas macias e com acabamento luminoso, sem efeito oleoso."},
 {"h":"lip-case","name":"RHODE LIP CASE","cor":"\u00danico","eur":50,"w":0.2,"sizes":IPHONES,"tags":["rhode","hailey bieber","acessorios","capa de celular","novidades"],
  "desc":"Capa de celular em silicone (bubble) da Rhode que mantem seu lip a mao. Toque macio e parte traseira 'puffy' para pegada facil; compativel com modelos selecionados de iPhone (13 a 17) e com o Peptide Lip Treatment ou Tint. Disponivel nos tons Colada, Bronze, Black, Grey, Pretzel e Sweet Pea."},
 {"h":"the-peptide-lip-tint-set","name":"RHODE THE PEPTIDE LIP TINT SET","cor":"\u00danico","eur":94,"w":0.3,"tags":["rhode","hailey bieber","labios","kit","novidades"],
  "desc":"Set da Rhode para montar sua colecao de Peptide Lip Tint em quatro tons a escolha. Formula nutritiva que hidrata e repoe os labios, com acabamento glossy de alto brilho e leve cor. Colecao completa na formula aprimorada."},
 {"h":"peptide-present-pretzel","name":"RHODE PEPTIDE PRESENT PRETZEL","cor":"Pretzel","eur":16,"w":0.1,"tags":["rhode","hailey bieber","labios","pretzel","novidades"],
  "desc":"Versao mini edicao limitada dos labios mais amados da Rhode, embrulhada em caixa-ornamento com laco para pendurar: Peptide Lip Tint ou Treatment com aroma. Formula premiada que derrete nos labios com acabamento hidratado e glossy."},
 {"h":"the-refresh-set","name":"RHODE THE REFRESH SET","cor":"\u00danico","eur":83,"w":0.3,"tags":["rhode","hailey bieber","skincare","kit","novidades"],
  "desc":"Set da Rhode com tres essenciais para um refresh rapido: Peptide Eye Prep (desincha e ilumina a area dos olhos), Peptide Lip Boost (preenche e hidrata visivelmente os labios) e a mini Glazing Mist (borrifa a qualquer hora para hidratacao e glow o dia todo)."},
 {"h":"highlight-milk-02","name":"RHODE HIGHLIGHT MILK 02","cor":"02","eur":37,"w":0.15,"tags":["rhode","hailey bieber","iluminador","02","novidades"],
  "desc":"Iluminador hibrido da Rhode (tom 02) que realca a pele nua e a maquiagem com acabamento shimmer e luminoso. Feito com a formula assinatura da Glazing Milk, entrega hidratacao clinicamente comprovada, beneficios de skincare e um brilho perolado suave."},
 {"h":"glazing-milk","name":"RHODE GLAZING MILK","cor":"\u00danico","sizes":GM,"pr":{GM[0]:42,GM[1]:26},"w":0.2,"tags":["rhode","hailey bieber","skincare","pele","novidades"],
  "desc":"Passo essencial de preparacao do skincare. A Glazing Milk da Rhode e um complexo potente e rico em nutrientes, de textura leitosa, que deixa a pele hidratada e com glow enquanto fortalece a barreira cutanea ao longo do tempo."},
 {"h":"peptide-lip-shape-press","name":"RHODE PEPTIDE LIP SHAPE PRESS","cor":"Press","eur":32,"w":0.1,"tags":["rhode","hailey bieber","labios","press","novidades"],
  "desc":"Peptide Lip Shape da Rhode, no tom Press, que combina cor soft-focus e skincare de alta performance para dar dimensao aos labios. Mais cremoso e uniforme que um lapis labial, desliza criando efeito contornado e entrega ingredientes que realcam visivelmente os labios."},
 {"h":"peptide-eye-prep-r-icon","name":"RHODE PEPTIDE EYE PREP","cor":"\u00danico","eur":33,"w":0.15,"tags":["rhode","hailey bieber","skincare","olhos","novidades"],
  "desc":"Peptide Eye Prep da Rhode: patches de hidrogel geladinhos que desincham e iluminam a area dos olhos, ajudando a reduzir a aparencia de linhas finas e olheiras. Use na rotina, no prep de maquiagem ou leve para qualquer lugar quando os olhos precisarem de um refresh."},
 {"h":"barrier-butter","name":"RHODE BARRIER BUTTER","cor":"\u00danico","sizes":BB,"pr":{BB[0]:47,BB[1]:29},"w":0.2,"tags":["rhode","hailey bieber","skincare","pele","novidades"],
  "desc":"Balsamo de hidratacao intensiva da Rhode para uso noturno. Formula amanteigada que fortalece a barreira cutanea e sela a hidratacao por ate 24h, restaurando a maciez e a elasticidade naturais da pele."},
 {"h":"full-rhode-kit","name":"RHODE THE RHODE KIT","cor":"\u00danico","eur":153,"w":0.5,"tags":["rhode","hailey bieber","skincare","kit","novidades"],
  "desc":"Kit da Rhode com os essenciais classicos de skincare, na bubble bag da marca. Formulados para nutricao maxima da barreira, tem toque dreamy e sao multitarefa na rotina: use de manha e a noite, sozinhos ou com outros produtos, inclusive misturados a maquiagem."},
 {"h":"the-pocket-blush-set","name":"RHODE THE POCKET BLUSH SET","cor":"\u00danico","eur":180,"w":0.4,"tags":["rhode","hailey bieber","blush","kit","novidades"],
  "desc":"Set da Rhode para montar sua colecao de Pocket Blush em seis tons a escolha. Blush em creme de bolso que desperta bochechas e labios com rubor acetinado e difuso, de longa duracao; formula leve que hidrata e deixa acabamento luminoso, sem efeito oleoso."},
 {"h":"peptide-lip-treatment-rhode-vanilla","name":"RHODE PEPTIDE LIP TREATMENT RHODE VANILLA","cor":"Rhode Vanilla","eur":26,"w":0.1,"tags":["rhode","hailey bieber","labios","rhode vanilla","novidades"],
  "desc":"Peptide Lip Treatment da Rhode, no aroma Rhode Vanilla. Formula nutritiva que hidrata e repoe os labios com acabamento glossy de alto brilho. Tamanho: 10ml / .3 fl oz. Colecao completa na formula aprimorada, com toque suave e duradouro."},
 {"h":"glazing-mist","name":"RHODE GLAZING MIST","cor":"\u00danico","sizes":GMI,"pr":{GMI[0]:39,GMI[1]:26},"w":0.2,"tags":["rhode","hailey bieber","skincare","pele","novidades"],
  "desc":"Glazing Mist da Rhode: bruma superfina para pele glazed instantanea onde voce estiver. Borrifa a qualquer momento para hidratacao e glow ao longo do dia."},
 {"h":"the-peptide-lip-shape-set","name":"RHODE THE PEPTIDE LIP SHAPE SET","cor":"\u00danico","eur":122,"w":0.3,"tags":["rhode","hailey bieber","labios","kit","novidades"],
  "desc":"Set da Rhode de Peptide Lip Shape que combina cor soft-focus e skincare de alta performance para dar dimensao aos labios, com efeito contornado cremoso e uniforme, em tons a escolha."},
 {"h":"the-peptide-lip-combos","name":"RHODE THE PEPTIDE LIP COMBOS","cor":"\u00danico","eur":56,"w":0.25,"tags":["rhode","hailey bieber","labios","kit","novidades"],
  "desc":"Combo de labios da Rhode reunindo os queridinhos Peptide da marca: hidratacao e brilho com a formula premiada que derrete nos labios, em combinacoes a escolha."},
]
out=[]
for p in P:
    sizes=p.get("sizes",["\u00danico"])
    item={"name":p["name"],"brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
      "color":p["cor"],"descricao":p["desc"],
      "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","Pronta entrega / importado"],
      "seo_title":f"{p['name'].title()}"[:70],
      "seo_description":(f"{p['name'].title()} da Rhode (Hailey Bieber). Original, importado, em ate 12x no cartao.")[:160],
      "tags":p["tags"],"sizes":sizes,"category_id":CAT,"weight":p["w"],"stock":2,
      "shopify_url":BASEURL+p["h"]}
    if "pr" in p:
        item["prices_by_size"]={k:preco(v) for k,v in p["pr"].items()}
        item["price_brl"]=min(item["prices_by_size"].values())
    else:
        item["price_brl"]=preco(p["eur"])
    out.append(item)
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/rhode_holiday.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out:
    extra=(" | por tam: "+" ".join(f"{k}=R${v}" for k,v in x.get("prices_by_size",{}).items())) if "prices_by_size" in x else ""
    print(x["name"],"| R$",x["price_brl"],"|",len(x["sizes"]),"tam"+extra)
