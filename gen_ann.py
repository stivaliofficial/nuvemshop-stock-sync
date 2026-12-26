# -*- coding: utf-8 -*-
"""Gera ann_camisas_camisetas_tops.json (ANN DEMEULEMEESTER feminino) p/ import_acne.py.
Fonte: ann_mini.json (dados validados por djb2). So produtos disponiveis (sz != []).
Preco: EUR*6.5 + 3700, arredondado p/ terminar em 7.
Numeracao: camisas IT (numerico) -> BR = IT-2 ; camisetas/tops em letras -> PP..3GG.
Descricoes em PT, 3a pessoa (a marca nao e nossa). Todas as fotos."""
import json, re
from decimal import Decimal, ROUND_HALF_UP

PRE = "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/"
CAT = 42635075
ADD = 3700

def preco7(eur):
    base = Decimal(str(eur)) * Decimal("6.5") + Decimal(ADD)
    return int(((base - 7) / 10).quantize(Decimal("1"), ROUND_HALF_UP)) * 10 + 7

LET = {"XS":"PP","S":"P","M":"M","L":"G","XL":"GG","XXL":"2GG","XXXL":"3GG"}

def conv_sizes(sz):
    """Devolve (sizes_br, nota_texto)."""
    if all(re.fullmatch(r"\d+", s) for s in sz):  # numerico IT -> BR = IT-2
        br = [str(int(s) - 2) for s in sz]
        eu = ",".join(sz)
        return br, f"Numeracao brasileira {', '.join(br)} (equivale ao tamanho europeu/italiano {eu})"
    else:  # letras
        br = [LET.get(s, s) for s in sz]
        eu = ",".join(sz)
        return br, f"Numeracao em letras {', '.join(br)} (equivale ao padrao europeu {eu})"

# ---- mapa PT por handle: (core_titulo, cor_pt, material, extra_detalhe, fit_note) ----
# core_titulo ja vem sem a marca; o titulo final = "ANN DEMEULEMEESTER {core} {cor}".upper()
M = {
 # ---------- CAMISAS (numerico) ----------
 "b0014539fa752-002": ("Camisa Storma Slim Fit com Renda", "Branco Natural", "100% Algodao",
    "Camisa de inspiracao alfaiataria com delicadas aplicacoes de renda, abotoamento frontal e punhos com acabamento rendado, em algodao de textura sutil. Fabricada na Italia",
    "Modelagem slim (justa ao corpo)"),
 "b0013790fa752-002": ("Camisa Alba Envelope Assimetrica", "Branco Natural", "100% Algodao",
    "Camisa de algodao com listras texturizadas discretas, frente transpassada em estilo envelope com decote V profundo e mangas longas com punhos abotoados. Fabricada na Italia",
    "Modelagem regular ampla (tamanho usual)"),
 "b0014336fa134-099": ("Camisa Otelli Smoking Slim Fit", "Preto", "100% Seda",
    "Camisa smoking em seda lavada acetinada, com abotoamento frontal, detalhe aberto na lateral e mangas longas com punhos abotoados. Fabricada na Italia",
    "Modelagem slim (justa ao corpo)"),
 "b0010219fa749-378": ("Camisa Elisabeth Veludo Devore Rosas", "Carmesim", "82% Viscose, 18% Seda",
    "Camisa longa de alto conforto em veludo devore com padronagem de rosas, mangas longas, abotoamento frontal e caimento relaxado. Fabricada na Italia",
    "Modelagem oversize (para caimento justo, duas numeracoes abaixo da usual)"),
 "b0010219fa749-099": ("Camisa Elisabeth Veludo Devore", "Carmesim", "82% Viscose, 18% Seda",
    "Camisa longa de alto conforto em veludo devore com padronagem floral, mangas longas, abotoamento frontal e caimento relaxado. Fabricada na Italia",
    "Modelagem oversize (para caimento justo, duas numeracoes abaixo da usual)"),
 "b0010219fa026-099": ("Camisa Elisabeth High Comfort", "Preto", "100% Algodao",
    "Camisa longa de algodao leve, com colarinho classico, abotoamento, ombros caidos, mangas longas com punhos abotoados e barra alongada, de caimento oversize torcido. Fabricada na Italia",
    "Modelagem oversize"),
 "b0010219fa026-002": ("Camisa Elisabeth High Comfort", "Branco", "100% Algodao",
    "Camisa longa de algodao leve, com colarinho classico, abotoamento, ombros caidos, mangas longas com punhos abotoados e barra alongada, de caimento oversize torcido. Fabricada na Italia",
    "Modelagem oversize"),
 "b0014835fa752-002": ("Camisa Tonette Plastron de Renda", "Branco", "100% Algodao",
    "Camisa em algodao ajour leve com plastron de renda franzida, abotoamento frontal e modelagem slim. Fabricada na Italia",
    "Modelagem slim (justa ao corpo)"),
 "b0014835fa752-099": ("Camisa Tonette Plastron de Renda", "Preto", "100% Algodao",
    "Camisa em algodao ajour leve com plastron de renda franzida, abotoamento frontal e modelagem slim. Fabricada na Italia",
    "Modelagem slim (justa ao corpo)"),
 "b0014811fa752-002": ("Camisa Otine com Babados", "Branco", "100% Algodao",
    "Camisa em algodao ajour leve com colarinho e barra em babados, abotoamento frontal e mangas 3/4 com punhos em babado. Fabricada na Italia",
    "Modelagem alfaiataria (tailored)"),
 "b0014811fa132-099": ("Camisa Otine com Babados", "Preto", "100% Seda",
    "Camisa em georgette com acabamento em renda, gola alta, abotoamento frontal, peitilho quadrado, mangas 3/4 e barra e punhos em babados. Fabricada na Italia",
    "Modelagem alfaiataria (tailored)"),
 "b0014812fa763-230": ("Camisa Chantal Gola Laco", "Amendoa", "100% Seda",
    "Camisa em chiffon leve estampado, com gola em laco lavalliere e punhos abotoados. Fabricada na Italia",
    "Caimento fluido"),
 "b0014812fa806-330": ("Camisa Chantal Gola Laco", "Rosa Perola", "61% Viscose, 39% Acetato",
    "Camisa em jacquard creponne de viscose, com gola em laco e punhos abotoados, de silhueta fluida. Fabricada na Italia",
    "Caimento fluido"),
 # ---------- TOPS / CAMISETAS (letras) ----------
 "b0014523fa698-002": ("Top Cropped Isaka com Renda", "Branco", "100% Algodao",
    "Top cropped em malha waffle com aplicacoes de renda e abotoamento frontal. Fabricado em Portugal",
    "Modelagem estreita (narrow)"),
 "b0014765fa637-003": ("Micro Camiseta Gitti East Of Eden", "Marfim e Preto", "100% Algodao",
    "Micro camiseta em malha vintage escovada com detalhes desgastados, gola redonda em contraste e estampa de letras nas costas. Fabricada em Portugal",
    None),
 "b0014764fa206-099": ("Camiseta Boxy Nikita Wait For Me Draft", "Preto", "100% Algodao",
    "Camiseta de modelagem relaxada e silhueta boxy, com mangas longas, gola careca e estampa grafica. Fabricada em Portugal",
    None),
 "b0014763fa698-098": ("Camiseta Boxy Nikita Le Voyage Imaginaire", "Preto", "100% Algodao",
    "Camiseta em malha waffle de algodao, modelagem relax e silhueta boxy, mangas longas, gola careca e estampa 'Le Voyage Imaginaire' nas costas. Fabricada em Portugal",
    None),
 "b0014760fa206-003": ("Micro Camiseta Floor Frame Farewell Ballad", "Marfim", "100% Algodao",
    "Micro camiseta em algodao macio, gola careca, mangas curtas e estampa grafica frontal, de caimento relaxado. Fabricada em Portugal",
    None),
 "b0014759fa206-099": ("Micro Camiseta Floor East Of Eden", "Preto", "100% Algodao",
    "Micro camiseta em malha de algodao leve, com gola redonda e barra curva. Fabricada em Portugal",
    None),
 "b0014758fa206-099": ("Camiseta Boxy Frieke Angel Voice Script", "Preto", "100% Algodao",
    "Camiseta de modelagem relax e silhueta boxy, gola careca, mangas curtas e estampa 'Angel Voice Script' nas costas. Fabricada em Portugal",
    None),
 "b0014757fa206-099": ("Camiseta Boxy Frieke Silent Eyes", "Preto", "100% Algodao",
    "Camiseta em malha escovada com estampa grafica 'Silent Eyes', caimento relaxado boxy e mangas curtas. Fabricada em Portugal",
    None),
 "b0014756fa206-099": ("Camiseta Aga Dialogue Lines", "Preto", "100% Algodao",
    "Camiseta em malha escovada com estampa exclusiva 'Dialogue Lines' nas costas e caimento relaxado. Fabricada em Portugal",
    None),
 "b0014755fa206-003": ("Camiseta Fanie East Of Eden Screen", "Marfim", "100% Algodao",
    "Camiseta em malha escovada com estampa serigrafica 'East of Eden', mangas curtas, gola careca classica e caimento relaxado. Fabricada em Portugal",
    None),
 "b0014755fa206-099": ("Camiseta Fanie East Of Eden Screen", "Preto", "100% Algodao",
    "Camiseta em malha escovada com estampa serigrafica 'East of Eden', mangas curtas, gola careca classica e caimento relaxado. Fabricada em Portugal",
    None),
 "b0015336fa861-d0035": ("Top Cropped Raglan Eyes Without A Face", "Preto Desbotado", "100% Algodao",
    "Top cropped de mangas raglan longas, textura amassada (wrinkled), com estampa 'Eyes Without a Face' na frente e grafismo nas costas. Fabricado em Portugal",
    None),
 "b0015335fa861-099": ("Camiseta Billy Idol Portrait", "Preto", "100% Algodao",
    "Camiseta em malha vintage delave escovada, design ombro a ombro (off-shoulder), caimento oversize e estampa de retrato. Fabricada em Portugal",
    None),
 "b0015334fa861-003": ("Micro Camiseta Wants You", "Marfim", "100% Algodao",
    "Micro camiseta em malha vintage delave escovada com estampa 'Wants You', de estilo micro. Fabricada em Portugal",
    None),
 "b0014681fa206-003": ("Camiseta Boxy Nikita School Boy", "Branco", "100% Algodao",
    "Camiseta de mangas longas, silhueta boxy, com estampa grafica 'School Boy' nas costas, ombros caidos, gola careca canelada e caimento relaxado. Fabricada em Portugal",
    "Modelagem oversize"),
 "b0014679fa206-003": ("Micro Camiseta Floor Le Voyou", "Marfim", "100% Algodao",
    "Micro camiseta em malha escovada com estampa grafica 'Le Voyou', gola careca, mangas curtas e modelagem slim. Fabricada em Portugal",
    "Modelagem estreita (narrow)"),
 "b0014677fa206-099": ("Camiseta Aga Lost Letter", "Preto", "100% Algodao",
    "Camiseta em malha escovada com estampa artistica 'Lost Letter' nas costas, mangas curtas, gola careca e caimento relaxado. Fabricada em Portugal",
    "Modelagem oversize"),
 "b0014677fa206-003": ("Camiseta Aga Lost Letter", "Marfim", "100% Algodao",
    "Camiseta em malha escovada com estampa artistica 'Lost Letter' nas costas, mangas curtas, gola careca e caimento relaxado. Fabricada em Portugal",
    "Modelagem oversize"),
 "b0014482fa790-098": ("Micro Camiseta Floor AD Emblem", "Preto Desbotado", "100% Algodao",
    "Micro camiseta em malha com efeito lavado (washed-out) e estampa 'AD Emblem', mangas curtas, gola careca e barra curva. Fabricada em Portugal",
    "Modelagem estreita (narrow)"),
 "b0014238fa206-003": ("Camiseta Agneta Colarinho Removivel", "Marfim", "100% Algodao",
    "Camiseta em malha escovada de caimento relaxado, com colarinho removivel e mangas curtas. Fabricada em Portugal",
    "Modelagem oversize"),
 "b0014244fa757-295": ("Camiseta Boxy Nikita The Velvet Evening", "Camelo", "100% Algodao",
    "Camiseta em malha waffle delave, modelagem relax e silhueta boxy, com estampa 'The Velvet Evening'. Fabricada em Portugal",
    "Modelagem oversize boxy"),
 "b0014240fa206-003": ("Micro Camiseta Floor Monograma", "Marfim", "100% Algodao",
    "Micro camiseta em malha escovada com bordado de monograma. Fabricada em Portugal",
    "Modelagem estreita (narrow)"),
 "b0014236fa206-099": ("Camiseta Fanie The Return Of Light", "Preto", "100% Algodao",
    "Camiseta de algodao com gola redonda e modelagem standard, com estampa 'The Return of Light'. Fabricada em Portugal",
    "Modelagem regular (tamanho usual)"),
 "b0014236fa206-003": ("Camiseta Fanie The Return Of Light", "Marfim", "100% Algodao",
    "Camiseta de algodao com gola redonda e modelagem standard, com estampa 'The Return of Light'. Fabricada em Portugal",
    "Modelagem regular (tamanho usual)"),
 "b0014240fa206-099": ("Micro Camiseta Floor Monograma Manga Curta", "Preto", "100% Algodao",
    "Micro camiseta em malha escovada com bordado de monograma. Fabricada em Portugal",
    "Modelagem estreita (narrow)"),
 "b0014239fa206-099": ("Micro Camiseta Floor Monograma Soft", "Preto", "100% Algodao",
    "Micro camiseta de malha macia com bordado de monograma e mangas curtas, de toque suave. Fabricada em Portugal",
    "Modelagem estreita (narrow)"),
 "b0014239fa206-003": ("Micro Camiseta Floor Monograma Soft", "Marfim", "100% Algodao",
    "Micro camiseta de malha macia com bordado de monograma e mangas curtas, de toque suave. Fabricada em Portugal",
    "Modelagem estreita (narrow)"),
 "b0012545fa045-099": ("Camiseta Fanie Holy", "Preto", "100% Algodao",
    "Camiseta de algodao com gola careca, mangas curtas, estampa grafica 'Holy' e modelagem standard. Fabricada em Portugal",
    None),
 "b0012545fa045-001": ("Camiseta Fanie Holy", "Branco", "100% Algodao",
    "Camiseta de algodao com gola careca, mangas curtas, estampa grafica 'Holy' e modelagem standard. Fabricada em Portugal",
    None),
}

# ---- titulo em INGLES (padrao da loja): modelo + print como no site; cor em ingles ----
EN = {
 "b0014539fa752-002": "Storma Slim Fit Shirt with Lace",
 "b0013790fa752-002": "Alba Asymmetric Wrap Shirt",
 "b0014336fa134-099": "Otelli Slim Fit Tuxedo Shirt",
 "b0010219fa749-378": "Elisabeth Long High Comfort Shirt Roses Devore Velvet",
 "b0010219fa749-099": "Elisabeth Long High Comfort Shirt Devore Velvet",
 "b0010219fa026-099": "Elisabeth Long High Comfort Shirt",
 "b0010219fa026-002": "Elisabeth Long High Comfort Shirt",
 "b0014835fa752-002": "Tonette Lace Plastron Shirt",
 "b0014835fa752-099": "Tonette Lace Plastron Shirt",
 "b0014811fa752-002": "Otine Ruffled Frame Shirt",
 "b0014811fa132-099": "Otine Ruffled Frame Shirt",
 "b0014812fa763-230": "Chantal Bow Tie Collar Shirt",
 "b0014812fa806-330": "Chantal Bow Tie Collar Shirt",
 "b0014523fa698-002": "Isaka Cropped Shirt with Lace",
 "b0014765fa637-003": "Gitti East Of Eden Micro T-Shirt",
 "b0014764fa206-099": "Nikita Relax Fit Boxy T-Shirt Wait For Me Draft",
 "b0014763fa698-098": "Nikita Relax Fit Boxy T-Shirt Le Voyage Imaginaire",
 "b0014760fa206-003": "Floor Micro T-Shirt Frame Farewell Ballad",
 "b0014759fa206-099": "Floor East Of Eden Micro T-Shirt",
 "b0014758fa206-099": "Frieke Relax Fit Boxy T-Shirt Angel Voice Script",
 "b0014757fa206-099": "Frieke Relax Fit Boxy T-Shirt Silent Eyes",
 "b0014756fa206-099": "Aga High Comfort T-Shirt Dialogue Lines",
 "b0014755fa206-003": "Fanie Standard T-Shirt East Of Eden Screen",
 "b0014755fa206-099": "Fanie Standard T-Shirt East Of Eden Screen",
 "b0015336fa861-d0035": "Wrinkled Cropped Raglan Top Eyes Without A Face",
 "b0015335fa861-099": "Billy Idol T-Shirt Portrait",
 "b0015334fa861-003": "Micro T-Shirt Wants You",
 "b0014681fa206-003": "Nikita Relax Fit Long Sleeve Boxy T-Shirt School Boy",
 "b0014679fa206-003": "Floor Micro T-Shirt Le Voyou",
 "b0014677fa206-099": "Aga High Comfort T-Shirt Lost Letter",
 "b0014677fa206-003": "Aga High Comfort T-Shirt Lost Letter",
 "b0014482fa790-098": "Floor Micro T-Shirt AD Emblem",
 "b0014238fa206-003": "Agneta High Comfort T-Shirt Detachable Collar",
 "b0014244fa757-295": "Nikita Relax Fit Boxy T-Shirt The Velvet Evening",
 "b0014240fa206-003": "Floor Micro T-Shirt Monogram",
 "b0014236fa206-099": "Fanie Standard T-Shirt The Return Of Light",
 "b0014236fa206-003": "Fanie Standard T-Shirt The Return Of Light",
 "b0014240fa206-099": "Floor Micro T-Shirt Monogram Short Sleeve",
 "b0014239fa206-099": "Floor Micro T-Shirt Monogram Soft",
 "b0014239fa206-003": "Floor Micro T-Shirt Monogram Soft",
 "b0012545fa045-099": "Fanie Standard Fit T-Shirt Holy",
 "b0012545fa045-001": "Fanie Standard Fit T-Shirt Holy",
}
COR_EN = {
 "Branco Natural": "Natural White", "Branco": "White", "Preto": "Black",
 "Carmesim": "Crimson", "Amendoa": "Almond", "Rosa Perola": "Pearl Pink",
 "Marfim": "Ivory", "Marfim e Preto": "Ivory/Black", "Preto Desbotado": "Faded Black",
 "Camelo": "Camel",
}

def key(handle):
    # pega o trecho b00XXXXXXfaYYY-ZZZ (codigo + cor) do fim do handle
    m = re.search(r"(b\d{7}[a-z]{2}\d{3}(?:-[a-z0-9]+)?)$", handle)
    return m.group(1) if m else handle

def main():
    data = json.load(open("/home/claude/ann_mini.json", encoding="utf-8"))
    out = []
    faltando = []
    for p in data:
        if not p["sz"]:
            continue  # sold out
        k = key(p["h"])
        if k not in M:
            faltando.append((k, p["t"]))
            continue
        core, cor, material, det, fit = M[k]
        eur = float(p["pr"])
        preco = preco7(eur)
        br, nota = conv_sizes(p["sz"])
        imgs = [PRE + f for f in p["im"]]
        en_core = EN[k]
        cor_en = COR_EN[cor]
        nome = f"ANN DEMEULEMEESTER {en_core} {cor_en}".upper()
        # descricao 3a pessoa (PT)
        desc = f"{det}. {core} da Ann Demeulemeester, na cor {cor.lower()}."
        bullets = [f"Material: {material}", det + ".", nota]
        if fit:
            bullets.append(fit + ".")
        bullets.append("Peca original Ann Demeulemeester, importada · pronta entrega")
        tipo = "Camisa" if core.lower().startswith("camisa") else ("Top" if core.lower().startswith("top") else "Camiseta")
        seo_t = f"{en_core} Ann Demeulemeester {cor_en}"[:70]
        seo_d = (f"{core} da Ann Demeulemeester em {cor.lower()}. Original, importada, "
                 f"em ate 12x no cartao. Compre na Stivali.")[:160]
        tags = ["ann demeulemeester", "feminino", tipo.lower(), cor_en.lower()]
        out.append({
            "name": nome, "brand": "Ann Demeulemeester", "marca_header": "ANN DEMEULEMEESTER",
            "secao": "CAIMENTO & MATERIAL", "images": imgs, "color": cor,
            "price_brl": float(preco), "descricao": desc, "caimento_material": bullets,
            "seo_title": seo_t, "seo_description": seo_d, "tags": tags,
            "sizes": br, "category_id": CAT, "weight": 0.4, "stock": 1,
        })
    # checa nomes duplicados
    from collections import Counter
    dups = [n for n, c in Counter(x["name"] for x in out).items() if c > 1]
    json.dump(out, open("/home/claude/nuvemshop-stock-sync/ann_camisas_camisetas_tops.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("gerados:", len(out))
    print("faltando no mapa:", faltando)
    print("nomes duplicados:", dups)
    # amostra
    for x in out[:3]:
        print(x["name"], "| R$", x["price_brl"], "|", x["sizes"], "|", len(x["images"]), "fotos")

main()
