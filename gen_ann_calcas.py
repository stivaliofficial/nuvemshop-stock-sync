# -*- coding: utf-8 -*-
"""Gera ann_calcas_shorts.json (ANN DEMEULEMEESTER feminino) p/ import_acne.py.
Fonte: ann_calcas_mini.json (validado djb2, dedup por handle). So disponiveis (sz!=[]).
Exclui saia (Pauline). Preco EUR*6.5+3700 (termina em 7).
Numeracao: jeans(cintura 25-30)->BR jeans ; alfaiataria IT->BR(-2) ; letras->PP..3GG.
Titulo em INGLES; descricao PT 3a pessoa; todas as fotos."""
import json, re
from decimal import Decimal, ROUND_HALF_UP

PRE = "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/"
CAT = 42635076
ADD = 3700

def preco7(eur):
    base = Decimal(str(eur)) * Decimal("6.5") + Decimal(ADD)
    return int(((base - 7) / 10).quantize(Decimal("1"), ROUND_HALF_UP)) * 10 + 7

LET = {"XS":"PP","S":"P","M":"M","L":"G","XL":"GG","XXL":"2GG","XXXL":"3GG"}
WAIST = {"25":"36","26":"38","27":"40","28":"42","29":"44","30":"46","24":"34","31":"48","32":"48"}

def conv_sizes(sz):
    if all(re.fullmatch(r"\d+", s) for s in sz):
        if max(int(s) for s in sz) < 34:   # cintura jeans
            br = [WAIST.get(s, s) for s in sz]
            return br, f"Numeracao brasileira {', '.join(br)} (equivale a cintura internacional {', '.join(sz)})"
        else:                               # alfaiataria IT
            br = [str(int(s) - 2) for s in sz]
            return br, f"Numeracao brasileira {', '.join(br)} (equivale ao tamanho europeu/italiano {', '.join(sz)})"
    else:
        br = [LET.get(s, s) for s in sz]
        return br, f"Numeracao em letras {', '.join(br)} (equivale ao padrao europeu {', '.join(sz)})"

# handle completo -> (en_core, cor_en, cor_pt, material, det_pt, fit_pt|None)
M = {
 "woman-ann-demeulemeester-clothing-trousers-b0014543fa787-053": ("Jakoba 5-Pockets Straight Leg Loose Trousers","Vintage Blue","Azul Vintage","100% Algodao (denim)",
   "Calca jeans em denim de algodao com lavagem vintage, detalhes desgastados, cinco bolsos, passantes de cinto, perna reta e caimento amplo (loose). Fabricada na Italia","Caimento amplo com cintura baixa"),
 "woman-ann-demeulemeester-clothing-jeans-b0014555fa788-098": ("Annela 5-Pockets Straight Leg Loose Trousers Side Bands","Faded Black","Preto Desbotado","100% Algodao (denim)",
   "Calca jeans preto desbotado com design de cinco bolsos, faixas laterais com acabamento desfiado, perna reta e caimento amplo. Fabricada na Italia","Caimento amplo com cintura baixa"),
 "woman-ann-demeulemeester-clothing-jeans-b0013781fa769-052": ("Vive 5 Pocket Jeans","Sky Blue","Azul Celeste","100% Algodao (denim)",
   "Calca jeans com lavagem stonewashed envelhecida, design classico de cinco bolsos, passantes de cinto, fechamento com ziper e botao, perna reta e caimento relaxado. Fabricada na Italia","Caimento regular (tamanho usual)"),
 "woman-ann-demeulemeester-clothing-trousers-b0013624fa770-056": ("Genova 5-Pockets Relaxed Flared Trousers","Deep Blue","Azul Profundo","100% Algodao (denim)",
   "Calca jeans em denim stonewashed oleado, pernas flare, caimento relaxado, design classico de cinco bolsos e fechamento com botao e ziper. Fabricada na Italia","Caimento regular (tamanho usual)"),
 "woman-ann-demeulemeester-clothing-trousers-b0013624fa756-295": ("Genoveva 5-Pockets Relaxed Flared Trousers","Camel","Camelo","100% Algodao (denim)",
   "Calca jeans com ziper e botao frontais aparentes, construcao de cinco bolsos com passantes de cinto e caimento relaxado flare de perna ampla. Fabricada na Italia","Caimento oversize (para caimento justo, uma numeracao abaixo da usual)"),
 "woman-ann-demeulemeester-clothing-jeans-b0014029fa038-099": ("Toos Slim Fit Bootcut Trousers","Black","Preto","100% Algodao (denim)",
   "Calca jeans de cintura alta e barra bootcut, design de cinco bolsos com passantes de cinto e fechamento com botao e ziper. Fabricada na Italia","Modelagem slim (justa ao corpo)"),
 "woman-ann-demeulemeester-clothing-trousers-b0013624fa038-099": ("Genoveva 5-Pockets Relaxed Flared Trousers","Black","Preto","100% Algodao (denim)",
   "Calca jeans de caimento relaxado, design flare e estilo cinco bolsos. Fabricada na Italia","Caimento oversize"),
 "woman-ann-demeulemeester-clothing-trousers-b0013781fa038-099": ("Vive 5-Pockets Straight Leg Trousers","Black","Preto","100% Algodao",
   "Calca de algodao macio com passantes de cinto, fechamento com botao e ziper, design de cinco bolsos, perna ampla e caimento reto. Fabricada na Italia","Caimento regular (tamanho usual)"),
 "woman-ann-demeulemeester-clothing-jeans-b0010196fa038-099": ("Kristel 5-Pocket High Comfort Trousers","Black","Preto","100% Algodao (denim)",
   "Calca jeans com passantes de cinto, fita grosgrain assinatura removivel, fechamento com botao, cinco bolsos, perna ampla, caimento baggy e comprimento longo. Fabricada na Italia","Caimento oversize (para caimento justo, duas numeracoes abaixo da usual)"),
 "woman-ann-demeulemeester-clothing-trousers-b0014825fa807-003": ("Lydia Comfort Fluid Trousers","Ivory","Marfim","58% Seda, 42% Acrilico",
   "Calca fluida em viscose listrada, com passantes de cinto, pregas frontais, bolsos laterais, bolsos traseiros embutidos e perna ampla. Fabricada na Italia",None),
 "woman-ann-demeulemeester-clothing-trousers-b0014825fa806-330": ("Lydia Comfort Fluid Trousers","Pink","Rosa","61% Viscose, 39% Acetato",
   "Calca fluida em jacquard creponne de viscose, cintura alta, fechamento com ziper e botao, detalhe de pregas, perna ampla e caimento relaxado. Fabricada na Italia",None),
 "woman-ann-demeulemeester-clothing-trousers-b0014822fa805-d0064": ("Willa High Waisted Pleated Trousers","Brown/Chalk","Marrom/Giz","100% Viscose",
   "Calca fluida de viscose, cintura alta, design de pregas, perna ampla, padronagem risca de giz, fechamento com gancho e ziper e bolsos laterais. Fabricada na Italia",None),
 "woman-ann-demeulemeester-clothing-trousers-b0014825fa806-099": ("Lydia Comfort Fluid Trousers","Black","Preto","61% Viscose, 39% Acrilico",
   "Calca fluida em jacquard creponne de viscose, com passantes de cinto, fechamento com gancho e ziper, bolsos laterais e perna ampla. Fabricada na Italia",None),
 "woman-ann-demeulemeester-clothing-trousers-b0014822fa558-099": ("Willa High Waisted Pleated Trousers","Black","Preto","100% Viscose",
   "Calca de viscose de cintura alta, design de pregas, passantes de cinto, bolsos laterais e traseiros, perna ampla e caimento relaxado. Fabricada na Italia",None),
 "woman-ann-demeulemeester-clothing-trousers-b0014827fa647-099": ("Petrea Lounge Pants","Black","Preto","73% Acrilico, 27% Viscose",
   "Calca lounge em cetim de seda com avental e estampa 'Farewell', caimento relaxado, cintura com cordao e perna ampla. Fabricada na Italia","Caimento relaxado"),
 "woman-ann-demeulemeester-clothing-trousers-b0014515fa761-099": ("Mariko Pleated Front Trousers","Black","Preto","100% La",
   "Calca de alfaiataria em gabardine de la penteada, com design estruturado de pregas na frente, cintura com cinto e silhueta de perna ampla. Fabricada na Italia","Caimento oversize com cintura baixa"),
 "woman-ann-demeulemeester-clothing-trousers-b0014517fa760-d0091": ("Helse Wide Leg Cropped Trousers","Black/White","Preto/Branco","100% La",
   "Calca cropped de perna ampla em la padronagem Principe de Gales, com frente de pregas, passantes de cinto, bolsos laterais e traseiros e punhos forrados. Fabricada na Italia","Caimento solto com cintura regular"),
 "woman-ann-demeulemeester-clothing-trousers-b0014522fa766-002": ("Tahira Longjohns","White","Branco","100% Algodao",
   "Calca justa (longjohns) em malha pointelle canelada, com cos elastico, amarracoes ajustaveis no tornozelo e modelagem slim. Fabricada na Italia","Modelagem estreita (narrow)"),
 "woman-ann-demeulemeester-clothing-trousers-b0014271fa747-d0097": ("Adri Bootcut Trousers Chalk Stripe","Black/Grey","Preto/Cinza","62% Viscose, 37% La, 1% Algodao",
   "Calca bootcut em sarja de viscose e la com padronagem risca de giz, passantes de cinto, bolsos laterais e bolsos traseiros assimetricos. Fabricada na Italia","Modelagem slim com cos baixo"),
 "woman-ann-demeulemeester-clothing-trousers-b0013605fa747-d0097": ("Marke Comfort Lounge Pants","Black/Grey","Preto/Cinza","62% Viscose, 37% La, 1% Algodao",
   "Calca lounge em sarja de viscose e la com padronagem risca fina, avental com cinto, barra desfiada e silhueta de perna ampla. Fabricada na Italia","Caimento confortavel (para mais justo, uma numeracao abaixo da usual)"),
 "woman-ann-demeulemeester-clothing-trousers-b0014271fa710-099": ("Adri Bootcut Trousers Velvet","Black","Preto","75% Viscose, 25% Poliamida",
   "Calca bootcut em mescla de veludo froisse, cintura alta, frente lisa com passantes de cinto e perna flare. Fabricada na Italia","Modelagem slim com cos baixo"),
 "woman-ann-demeulemeester-clothing-trousers-b0014272fa753-099": ("Nevi Lounge Pants","Black","Preto","67% Viscose, 29% Seda, 4% Poliester",
   "Calca lounge em veludo com textura paisley bordada, cos elastico com cordao ajustavel e silhueta de perna ampla. Fabricada na Italia","Caimento solto (loose)"),
 "woman-ann-demeulemeester-clothing-trousers-b0013773fa709-099": ("Adri Bootcut Trousers","Black","Preto","100% Algodao",
   "Calca bootcut de algodao com passantes de cinto, bolsos laterais, bolso traseiro com botao e perna flare. Fabricada na Italia","Modelagem slim (justa ao corpo)"),
 "woman-ann-demeulemeester-clothing-trousers-b0010192fa558-099": ("Anneke Comfort Tailored Trousers","Black","Preto","100% Viscose",
   "Calca de alfaiataria em viscose, com passantes de cinto, fita grosgrain assinatura removivel, fechamento com gancho e ziper, bolsos laterais, bolsos traseiros assimetricos, perna ampla e caimento reto. Fabricada na Italia","Caimento oversize"),
 "woman-ann-demeulemeester-clothing-trousers-b0011423fa558-099": ("Maaike Flared Comfort Trousers","Black","Preto","100% Viscose",
   "Calca de viscose com passantes de cinto, perna ampla e caimento flare confortavel. Fabricada na Italia","Caimento regular (tamanho usual)"),
 "b0011423-fa207-099-maaike-comforttrousers": ("Maaike Flared Comfort Trousers Brushed Wool","Black","Preto","100% La Virgem",
   "Calca em la escovada com passantes de cinto, fechamento com gancho e ziper, bolsos laterais, bolsos traseiros assimetricos, perna flare e caimento confortavel. Fabricada na Italia","Caimento regular (tamanho usual)"),
 "b0010846-lt084-099-florence-leather-legging": ("Florence Leather Legging","Black","Preto","100% Couro (napa)",
   "Legging de couro em napa stretch acetinada, com cos elastico e caimento ajustado ao corpo. Fabricada na Italia","Caimento justo (tamanho usual)"),
 "woman-ann-demeulemeester-clothing-shorts-b0014823fa558-099": ("Kiana High Waisted Pleated Shorts Lace Border","Black","Preto","100% Viscose",
   "Short de viscose de cintura alta, com passantes de cinto, fechamento com gancho e ziper, pregas frontais, bolsos laterais, bolsos traseiros assimetricos, barra em renda e perna ampla. Fabricado na Italia",None),
 "woman-ann-demeulemeester-clothing-shorts-b0014341fa134-330": ("Anda Boxer Lace Border Satin","Black","Preto","100% Seda",
   "Short boxer em cetim de seda lavada com barra em renda, cos elastico com cordao ajustavel e caimento relaxado. Fabricado na Italia",None),
 "woman-ann-demeulemeester-clothing-shorts-b0014341fa134-003": ("Anda Boxer Lace Border","Ivory","Marfim","100% Seda",
   "Short boxer de seda com barra em renda, cos elastico e fechamento com cordao. Fabricado na Italia","Caimento regular (tamanho usual)"),
 "woman-ann-demeulemeester-clothing-shorts-b0014341fa134-099": ("Anda Boxer Lace Border","Black","Preto","100% Seda",
   "Short boxer de seda com barra em renda, cos elastico e fechamento com cordao. Fabricado na Italia","Caimento regular (tamanho usual)"),
}

def main():
    data = json.load(open("/home/claude/ann_calcas_mini.json", encoding="utf-8"))
    seen = set()
    out = []
    faltando = []
    for p in data:
        if p["h"] in seen:
            continue
        seen.add(p["h"])
        if not p["sz"]:
            continue
        if "skirts" in p["h"]:
            continue  # saia -> fora
        if p["h"] not in M:
            faltando.append((p["h"], p["t"]))
            continue
        en_core, cor_en, cor_pt, material, det, fit = M[p["h"]]
        preco = preco7(float(p["pr"]))
        br, nota = conv_sizes(p["sz"])
        imgs = [(f if f.startswith("http") else PRE + f) for f in p["im"]]
        nome = f"ANN DEMEULEMEESTER {en_core} {cor_en}".upper()
        desc = f"{det}. {en_core} da Ann Demeulemeester, na cor {cor_pt.lower()}."
        bullets = [f"Material: {material}", det + ".", nota]
        if fit:
            bullets.append(fit + ".")
        bullets.append("Peca original Ann Demeulemeester, importada · pronta entrega")
        low = (en_core + " " + p["h"]).lower()
        tipo = "Legging" if "legging" in low else ("Short" if "shorts" in p["h"] or "boxer" in low or "shorts" in low else ("Jeans" if ("jean" in low or "denim" in material.lower()) else "Calca"))
        seo_t = f"{en_core} Ann Demeulemeester {cor_en}"[:70]
        seo_d = (f"{en_core} da Ann Demeulemeester em {cor_pt.lower()}. Original, importada, "
                 f"em ate 12x no cartao. Compre na Stivali.")[:160]
        tags = ["ann demeulemeester", "feminino", tipo.lower(), cor_en.lower()]
        out.append({
            "name": nome, "brand": "Ann Demeulemeester", "marca_header": "ANN DEMEULEMEESTER",
            "secao": "CAIMENTO & MATERIAL", "images": imgs, "color": cor_en,
            "price_brl": float(preco), "descricao": desc, "caimento_material": bullets,
            "seo_title": seo_t, "seo_description": seo_d, "tags": tags,
            "sizes": br, "category_id": CAT, "weight": 0.6, "stock": 1,
        })
    from collections import Counter
    dups = [n for n, c in Counter(x["name"] for x in out).items() if c > 1]
    json.dump(out, open("/home/claude/nuvemshop-stock-sync/ann_calcas_shorts.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("gerados:", len(out))
    print("faltando no mapa:", faltando)
    print("duplicados:", dups)
    for x in out:
        print(x["name"], "| R$", int(x["price_brl"]), "|", x["sizes"], "|", len(x["images"]), "fotos")

main()
