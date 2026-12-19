# -*- coding: utf-8 -*-
"""RHODE holiday-shop -> rhode_holiday.json (cat 42699662 Novidades). Fonte rhodeskin.com/en-es.
Formula RHODE: EUR x 6.5 + 320 (termina .0/.5). Fotos via shopify_url.
TRAZ TODOS OS TONS das familias (pocket blush 13, highlight milk 4, lip treatment 5,
lip shape 14, peptide present 10) + sets/itens unicos. Titulo RHODE+nome, desc fiel PT 3a pessoa."""
import json
from decimal import Decimal
CAT=42699662
BASEURL="https://www.rhodeskin.com/en-es/products/"
def preco(eur):
    return float(Decimal(str(eur))*Decimal("6.5")+Decimal(320))
def title_shade(s):
    sp={"pbj":"PBJ"}
    if s.isdigit(): return s
    if s in sp: return sp[s]
    return " ".join(w.capitalize() for w in s.split("-"))

out=[]
def add(name,cor,eur,w,tags,desc,handle,sizes=None,prices=None):
    item={"name":name,"brand":"Rhode","marca_header":"RHODE","secao":"BENEF\u00cdCIOS",
      "color":cor,"descricao":desc,
      "caimento_material":["Produto 100% original Rhode (Hailey Bieber)","Pronta entrega / importado"],
      "seo_title":name.title()[:70],
      "seo_description":(name.title()+" da Rhode (Hailey Bieber). Original, importado, em ate 12x no cartao.")[:160],
      "tags":tags,"sizes":sizes or ["\u00danico"],"category_id":CAT,"weight":w,"stock":2,
      "shopify_url":BASEURL+handle,"imagens_por_url":True}
    if prices:
        item["prices_by_size"]={k:preco(v) for k,v in prices.items()}
        item["price_brl"]=min(item["prices_by_size"].values())
    else:
        item["price_brl"]=preco(eur)
    out.append(item)

# ---------- FAMILIAS (todos os tons) ----------
# Pocket Blush (13 tons, EUR 33)
blush=["piggy","sprinkle","juice-box","spicy-marg","freckle","tan-line","teacup","sleepy-girl","toasted-teddy","sun-soak","plum","date-cake","candy-apple"]
for h in blush:
    sh=title_shade(h)
    add(f"RHODE POCKET BLUSH {sh}".upper(),sh,33,0.15,["rhode","hailey bieber","blush",sh.lower(),"novidades"],
        f"Blush em creme de bolso da Rhode, no tom {sh}. Desperta bochechas e labios com um rubor acetinado e difuso, de longa duracao. Formula leve que hidrata a pele, deixando as bochechas macias e com acabamento luminoso, sem efeito oleoso.",
        "pocket-blush-"+h)
# Highlight Milk (4 tons, EUR 37)
for n in ["01","02","03","04"]:
    add(f"RHODE HIGHLIGHT MILK {n}",n,37,0.15,["rhode","hailey bieber","iluminador",n,"novidades"],
        f"Iluminador hibrido da Rhode (tom {n}) que realca a pele nua e a maquiagem com acabamento shimmer e luminoso. Feito com a formula assinatura da Glazing Milk, entrega hidratacao clinicamente comprovada, beneficios de skincare e um brilho perolado suave.",
        "highlight-milk-"+n)
# Peptide Lip Treatment (5 opcoes, EUR 26)  (base handle = unscented)
treat=[("strawberry-glaze","Strawberry Glaze"),("rhode-vanilla","Rhode Vanilla"),("salted-caramel","Salted Caramel"),("","Unscented"),("watermelon-slice","Watermelon Slice")]
for suf,sh in treat:
    handle="peptide-lip-treatment"+("-"+suf if suf else "")
    aroma = "sem aroma (unscented)" if sh=="Unscented" else f"no aroma {sh}"
    add(f"RHODE PEPTIDE LIP TREATMENT {sh}".upper(),sh,26,0.1,["rhode","hailey bieber","labios",sh.lower(),"novidades"],
        f"Peptide Lip Treatment da Rhode, {aroma}. Formula nutritiva que hidrata e repoe os labios com acabamento glossy de alto brilho. Tamanho: 10ml / .3 fl oz. Colecao completa na formula aprimorada, com toque suave e duradouro.",
        handle)
# Peptide Lip Shape (14 tons, EUR 32)
shapes=["lift","push","press","bend","squeeze","lunge","twist","balance","lean","jump","stretch","flex","spin","move"]
for h in shapes:
    sh=title_shade(h)
    add(f"RHODE PEPTIDE LIP SHAPE {sh}".upper(),sh,32,0.1,["rhode","hailey bieber","labios",sh.lower(),"novidades"],
        f"Peptide Lip Shape da Rhode, no tom {sh}, que combina cor soft-focus e skincare de alta performance para dar dimensao aos labios. Mais cremoso e uniforme que um lapis labial, desliza criando efeito contornado e entrega ingredientes que realcam visivelmente os labios.",
        "peptide-lip-shape-"+h)
# Peptide Present (10 aromas, EUR 16) - minis ornamento
present=["lemontini","sweet-pea","jelly-bean","pretzel","salty-tan","cinnamon-roll","pbj","espresso","passionfruit-jelly","rhode-vanilla"]
for h in present:
    sh=title_shade(h)
    add(f"RHODE PEPTIDE PRESENT {sh}".upper(),sh,16,0.1,["rhode","hailey bieber","labios",sh.lower(),"novidades"],
        f"Mini edicao limitada da Rhode (ornamento com laco para pendurar), no aroma {sh}: Peptide Lip Tint ou Treatment com formula premiada que derrete nos labios com acabamento hidratado e glossy.",
        "peptide-present-"+h)

# ---------- SETS / ITENS UNICOS (sem familia de tom) ----------
add("RHODE THE WINTER SKIN SET","\u00danico",112,0.4,["rhode","hailey bieber","skincare","kit","novidades"],
    "Set de inverno edicao limitada da Rhode, numa caixa-presente, que reune cinco essenciais diarios de skincare para hidratacao, suporte da barreira e glow. Inclui 5 minis da marca (como Caffeine Reset), ideais para levar na bagagem de mao ou deixar na prateleira para uma rotina de inverno sem esforco.","the-winter-skin-set")
add("RHODE THE PEPTIDE PRESENT SET","\u00danico",62,0.3,["rhode","hailey bieber","labios","kit","novidades"],
    "Set edicao limitada da Rhode com quatro versoes mini dos labios mais amados da marca, cada uma embrulhada em caixa-ornamento com laco para pendurar: Peptide Lip Tint ou Treatment com aroma. Formula premiada que derrete nos labios com acabamento hidratado e glossy.","the-peptide-present-set")
add("RHODE LIP CASE","\u00danico",50,0.2,["rhode","hailey bieber","acessorios","capa de celular","novidades"],
    "Capa de celular em silicone (bubble) da Rhode que mantem seu lip a mao. Toque macio e parte traseira 'puffy' para pegada facil; compativel com modelos selecionados de iPhone (13 a 17) e com o Peptide Lip Treatment ou Tint. Disponivel nos tons Colada, Bronze, Black, Grey, Pretzel e Sweet Pea.","lip-case",
    sizes=["iPhone 17 Pro","iPhone 17 Pro Max","iPhone 16 Pro","iPhone 16 Pro Max","iPhone 15","iPhone 15 Pro","iPhone 15 Pro Max","iPhone 14","iPhone 14 Pro","iPhone 14 Pro Max","iPhone 13","iPhone 13 Pro","iPhone 13 Pro Max"])
add("RHODE THE PEPTIDE LIP TINT SET","\u00danico",94,0.3,["rhode","hailey bieber","labios","kit","novidades"],
    "Set da Rhode para montar sua colecao de Peptide Lip Tint em quatro tons a escolha. Formula nutritiva que hidrata e repoe os labios, com acabamento glossy de alto brilho e leve cor. Colecao completa na formula aprimorada.","the-peptide-lip-tint-set")
add("RHODE THE REFRESH SET","\u00danico",83,0.3,["rhode","hailey bieber","skincare","kit","novidades"],
    "Set da Rhode com tres essenciais para um refresh rapido: Peptide Eye Prep (desincha e ilumina a area dos olhos), Peptide Lip Boost (preenche e hidrata visivelmente os labios) e a mini Glazing Mist (borrifa a qualquer hora para hidratacao e glow o dia todo).","the-refresh-set")
add("RHODE GLAZING MILK","\u00danico",None,0.2,["rhode","hailey bieber","skincare","pele","novidades"],
    "Passo essencial de preparacao do skincare. A Glazing Milk da Rhode e um complexo potente e rico em nutrientes, de textura leitosa, que deixa a pele hidratada e com glow enquanto fortalece a barreira cutanea ao longo do tempo.","glazing-milk",
    sizes=["Big (4.2 oz)","Little (1.7 oz)"],prices={"Big (4.2 oz)":42,"Little (1.7 oz)":26})
add("RHODE PEPTIDE EYE PREP","\u00danico",33,0.15,["rhode","hailey bieber","skincare","olhos","novidades"],
    "Peptide Eye Prep da Rhode: patches de hidrogel geladinhos que desincham e iluminam a area dos olhos, ajudando a reduzir a aparencia de linhas finas e olheiras. Use na rotina, no prep de maquiagem ou leve para qualquer lugar quando os olhos precisarem de um refresh.","peptide-eye-prep-r-icon")
add("RHODE BARRIER BUTTER","\u00danico",None,0.2,["rhode","hailey bieber","skincare","pele","novidades"],
    "Balsamo de hidratacao intensiva da Rhode para uso noturno. Formula amanteigada que fortalece a barreira cutanea e sela a hidratacao por ate 24h, restaurando a maciez e a elasticidade naturais da pele.","barrier-butter",
    sizes=["Big (3.4 oz)","Little (1.35 oz)"],prices={"Big (3.4 oz)":47,"Little (1.35 oz)":29})
add("RHODE THE RHODE KIT","\u00danico",153,0.5,["rhode","hailey bieber","skincare","kit","novidades"],
    "Kit da Rhode com os essenciais classicos de skincare, na bubble bag da marca. Formulados para nutricao maxima da barreira, tem toque dreamy e sao multitarefa na rotina: use de manha e a noite, sozinhos ou com outros produtos, inclusive misturados a maquiagem.","full-rhode-kit")
add("RHODE THE POCKET BLUSH SET","\u00danico",180,0.4,["rhode","hailey bieber","blush","kit","novidades"],
    "Set da Rhode para montar sua colecao de Pocket Blush em seis tons a escolha. Blush em creme de bolso que desperta bochechas e labios com rubor acetinado e difuso, de longa duracao; formula leve que hidrata e deixa acabamento luminoso, sem efeito oleoso.","the-pocket-blush-set")
add("RHODE GLAZING MIST","\u00danico",None,0.2,["rhode","hailey bieber","skincare","pele","novidades"],
    "Glazing Mist da Rhode: bruma superfina para pele glazed instantanea onde voce estiver. Borrifa a qualquer momento para hidratacao e glow ao longo do dia.","glazing-mist",
    sizes=["Big (2.7 oz)","Little (1.0 oz)"],prices={"Big (2.7 oz)":39,"Little (1.0 oz)":26})
add("RHODE THE PEPTIDE LIP SHAPE SET","\u00danico",122,0.3,["rhode","hailey bieber","labios","kit","novidades"],
    "Set da Rhode de Peptide Lip Shape que combina cor soft-focus e skincare de alta performance para dar dimensao aos labios, com efeito contornado cremoso e uniforme, em tons a escolha.","the-peptide-lip-shape-set")
add("RHODE THE PEPTIDE LIP COMBOS","\u00danico",56,0.25,["rhode","hailey bieber","labios","kit","novidades"],
    "Combo de labios da Rhode reunindo os queridinhos Peptide da marca: hidratacao e brilho com a formula premiada que derrete nos labios, em combinacoes a escolha.","the-peptide-lip-combos")

from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/rhode_holiday.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
import collections
fam=collections.Counter(t.split()[1] if t.startswith('RHODE ') else '?' for t in [x['name'] for x in out])
for x in out: print(" -",x["name"],"| R$",x["price_brl"])
