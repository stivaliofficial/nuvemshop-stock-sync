# -*- coding: utf-8 -*-
"""ANN DEMEULEMEESTER -> JAQUETAS da Stivali (cat 42635078).
Coletes + casacos/jaquetas femininos. Formula EUR*6.5+3700 final 7.
Numeracao italiana (alfaiataria) -> BR = IT-2, com equivalencia EU detalhada na descricao.
Titulo em ingles (ANN DEMEULEMEESTER + modelo + cor) MAIUSCULO. Descricao PT 3a pessoa. Todas as fotos.
Somente itens disponiveis (esgotados ja filtrados na coleta)."""
import json
from decimal import Decimal
CAT = 42635078

def round7(x):
    n = int(round(x)); off = (n-7) % 10; low = n-off; high = low+10
    return float(low if (n-low) <= (high-n) else high)

def preco(eur):
    return round7(float(Decimal(str(eur))*Decimal("6.5")+Decimal(3700)))

def titulo(model, color):
    return ("ANN DEMEULEMEESTER " + model + " " + color).upper().replace("  ", " ").strip()

IT2BR = {36:"34", 38:"36", 40:"38", 42:"40", 44:"42", 46:"44", 34:"32"}

def sizes_br(it_list):
    return [IT2BR[s] for s in it_list]

def equiv_bullet(it_list):
    parts = [f"IT {s} = BR {IT2BR[s]}" for s in it_list]
    return "Numeração italiana (IT) convertida para o padrão brasileiro: " + " · ".join(parts)

out = []
def add(model, color, eur, it_sizes, imgs, desc, bullets, seo_t, seo_d, weight):
    b = list(bullets) + [equiv_bullet(it_sizes)]
    out.append({
        "name": titulo(model, color),
        "brand": "Ann Demeulemeester",
        "marca_header": "ANN DEMEULEMEESTER",
        "secao": "CAIMENTO &amp; MATERIAL",
        "color": color,
        "price_brl": preco(eur),
        "images": imgs,
        "imagens_por_url": True,
        "descricao": desc,
        "caimento_material": b,
        "seo_title": seo_t[:70],
        "seo_description": seo_d[:160],
        "tags": ["ann demeulemeester", "importado"],
        "sizes": sizes_br(it_sizes),
        "category_id": CAT,
        "weight": weight,
        "stock": 1,
    })

# ---------------- COLETES ----------------
add("Jonatine Shawl Collar Waistcoat", "Black", 595, [40,42,44],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/Jonatine_waistcoat_cropped.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014535-FA762-099_b_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014535-FA762-099_b_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014535-FA762-099_b_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014535-FA762-099_b_4.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014535-FA762-099_b_5.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014535-FA762-099_b_6.jpg"],
 "O colete Jonatine da Ann Demeulemeester e confeccionado em veludo fluido e apresenta gola xale, fechamento por botoes de perola e bolsos frontais estruturados. As costas trazem um padrao de listras e um cadarco ajustavel na cintura, para um caimento sob medida.",
 ["Veludo fluido com gola xale", "Fechamento por botoes de perola", "Bolsos frontais estruturados",
  "Costas com padrao de listras e cadarco ajustavel na cintura", "Composicao: 82% viscose, 18% seda", "Made in Italy"],
 "Ann Demeulemeester Jonatine Shawl Collar Waistcoat Preto",
 "Colete Ann Demeulemeester Jonatine em veludo, gola xale e botoes de perola. Original, importado, ate 12x na Stivali.",
 0.6)

add("Stanse Classic Waistcoat", "Black/Mahogany/Ivory", 450, [40,42],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/Stanse_waistcoat_cropped.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-WA13-FA748-T0932_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-WA13-FA748-T0932_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-WA13-FA748-T0932_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-WA13-FA748-T0932_10.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-WA13-FA748-T0932_4.jpg"],
 "O colete classico Stanse da Ann Demeulemeester e feito em sarja de viscose listrada, com decote em V e fechamento por botoes. Tem barra assimetrica e, nas costas, um painel contrastante emendado com alcas com fivela, assinatura da marca.",
 ["Sarja de viscose listrada", "Decote em V e fechamento por botoes", "Barra assimetrica",
  "Costas com painel contrastante e alcas com fivela", "Composicao: 57% viscose, 36% algodao, 7% seda", "Made in Italy"],
 "Ann Demeulemeester Stanse Classic Waistcoat",
 "Colete Ann Demeulemeester Stanse em sarja de viscose listrada, decote em V. Original, importado, ate 12x na Stivali.",
 0.6)

add("Charlotte Classic Waistcoat", "Black", 790, [38,40,42,44],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/Charlotte_waistcoat_cropped.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2510-W-WA01-FA558-099_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2510-W-WA01-FA558-099_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2510-W-WA01-FA558-099_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2510-W-WA01-FA558-099_4.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2510-W-WA01-FA558-099_5.jpg"],
 "O colete classico Charlotte da Ann Demeulemeester e confeccionado em viscose listrada, com decote em V, fechamento por botoes e modelagem sem mangas. As costas trazem as caracteristicas alcas de gorgurao com fivela, assinatura da marca.",
 ["Viscose listrada", "Decote em V e fechamento por botoes", "Modelagem sem mangas",
  "Costas com alcas de gorgurao com fivela (assinatura da marca)", "Composicao: 100% viscose", "Made in Italy"],
 "Ann Demeulemeester Charlotte Classic Waistcoat Preto",
 "Colete Ann Demeulemeester Charlotte em viscose listrada, decote em V e alcas com fivela. Original, importado, ate 12x na Stivali.",
 0.6)

add("Bereta Shearling Waistcoat", "Black", 894, [36,38,40],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0011421-FR004-099_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0011421-FR004-099_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0011421-FR004-099_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0011421-FR004-099_4.jpg"],
 "O colete Bereta da Ann Demeulemeester e confeccionado em shearling de cordeiro, com recorte vazado na frente e modelagem sem mangas. Uma peca de caimento regular que une a maciez da pele a estetica depurada da marca.",
 ["Shearling de cordeiro", "Recorte vazado na frente", "Modelagem sem mangas",
  "Caimento regular", "Composicao: 100% shearling de cordeiro", "Made in Italy"],
 "Ann Demeulemeester Bereta Shearling Waistcoat Preto",
 "Colete Ann Demeulemeester Bereta em shearling de cordeiro com recorte vazado. Original, importado, ate 12x na Stivali.",
 1.2)

# ---------------- CASACOS / JAQUETAS ----------------
add("Sanita Destructured Long Fitted Coat", "Brown/Camel", 3213, [40],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014489-LT210-D0063_b_4.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014489-LT210-D0063_b_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014489-LT210-D0063_b_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014489-LT210-D0063_b_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014489-LT210-D0063_b_5.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014489-LT210-D0063_b_6.jpg"],
 "O casaco longo Sanita da Ann Demeulemeester e confeccionado em couro de cordeiro texturizado, com acabamento em camurca queimada. Tem cintura marcada por cinto, fechamento por botoes, lapelas largas e mangas longas, num desenho desestruturado e alongado.",
 ["Couro de cordeiro texturizado (camurca queimada)", "Cintura marcada por cinto", "Fechamento por botoes",
  "Lapelas largas e mangas longas", "Composicao: 100% couro de cordeiro", "Made in Italy"],
 "Ann Demeulemeester Sanita Long Fitted Coat Marrom/Camel",
 "Casaco longo Ann Demeulemeester Sanita em couro de cordeiro, cintura com cinto. Original, importado, ate 12x na Stivali.",
 2.2)

add("Zille Long Fur Coat with Shawl Collar", "Camel/Warm White", 4830, [38,40],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014490-FR009-D0026_4.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014490-FR009-D0026_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014490-FR009-D0026_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014490-FR009-D0026_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014490-FR009-D0026_8.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014490-FR009-D0026_7.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014490-FR009-D002_5.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/B0014490-FR009-D0026_6.jpg"],
 "O casaco longo Zille da Ann Demeulemeester e confeccionado em shearling de encaracolado vintage, com gola xale e silhueta full-length. Os punhos dobrados trazem aconchego a uma peca de elegancia atemporal.",
 ["Shearling de encaracolado vintage", "Gola xale", "Silhueta full-length (comprimento total)",
  "Punhos dobrados aconchegantes", "Composicao: 100% couro de cordeiro", "Made in Italy"],
 "Ann Demeulemeester Zille Long Fur Coat Camel/Warm White",
 "Casaco longo Ann Demeulemeester Zille em shearling vintage com gola xale. Original, importado, ate 12x na Stivali.",
 2.6)

add("Aldina High Comfort Pick Lapel Coat", "Mahogany", 1194, [40,42],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-389_10.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-389_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-389_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-389_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-389_4.jpg"],
 "O casaco Aldina da Ann Demeulemeester e confeccionado em mistura de la tipo beaver, com lapelas entalhadas, fechamento por botoes e mangas longas. Tem bolsos com aba e comprimento na altura do joelho, para uma silhueta estruturada.",
 ["Mistura de la tipo beaver", "Lapelas entalhadas", "Fechamento por botoes e mangas longas",
  "Bolsos com aba, comprimento na altura do joelho", "Composicao: 75% la, 25% poliamida", "Made in Italy"],
 "Ann Demeulemeester Aldina Pick Lapel Coat Mahogany",
 "Casaco Ann Demeulemeester Aldina em la beaver, lapelas entalhadas. Original, importado, ate 12x na Stivali.",
 1.8)

add("Arya Slim Fit Raglan Bomber", "Black", 894, [38,40,42,44],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-110R-FA647-099_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-110R-FA647-099_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-110R-FA647-099_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-110R-FA647-099_10.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-110R-FA647-099_4.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-110R-FA647-099_5.jpg"],
 "A jaqueta bomber Arya da Ann Demeulemeester e confeccionada em cady acetinado, com bordado 'Lovers Forever', acabamentos canelados listrados e fechamento por botoes. Tem mangas raglan e comprimento cropped, num caimento slim.",
 ["Cady acetinado", "Bordado 'Lovers Forever'", "Acabamentos canelados listrados",
  "Mangas raglan e comprimento cropped", "Composicao: 73% acetato, 27% viscose", "Made in Italy"],
 "Ann Demeulemeester Arya Slim Fit Raglan Bomber Preto",
 "Bomber Ann Demeulemeester Arya em cady acetinado com bordado Lovers Forever. Original, importado, ate 12x na Stivali.",
 0.9)

add("Maira Double Breasted Trench Coat", "Black", 1494, [40,42,44],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO53-FA207-099_10.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO53-FA207-099_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO53-FA207-099_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO53-FA207-099_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO53-FA207-099_6.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO53-FA207-099_4.jpg"],
 "O trench coat Maira da Ann Demeulemeester e confeccionado em la virgem escovada, com transpasse duplo e lapelas largas. Tem cintura marcada por cinto com fivela, alcas ajustaveis nas mangas e fenda nas costas.",
 ["La virgem escovada", "Transpasse duplo (double breasted) com lapelas largas", "Cintura marcada por cinto com fivela",
  "Alcas ajustaveis nas mangas e fenda nas costas", "Composicao: 100% la virgem", "Made in Italy"],
 "Ann Demeulemeester Maira Double Breasted Trench Coat Preto",
 "Trench coat Ann Demeulemeester Maira em la virgem escovada, transpasse duplo. Original, importado, ate 12x na Stivali.",
 1.9)

add("Arya Velvet Bomber Jacket", "Black", 954, [42,44],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/Arya_bomber_cropped.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-R-FA753-099_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-R-FA753-099_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-R-FA753-099_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-R-FA753-099_10.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-JA57-R-FA753-099_4.jpg"],
 "A jaqueta bomber Arya da Ann Demeulemeester e confeccionada em mistura de veludo com bordado paisley, fechamento por botoes de pressao prateados, gola curta e punhos canelados. Tem caimento slim com mangas raglan e comprimento levemente cropped.",
 ["Mistura de veludo com bordado paisley", "Botoes de pressao prateados", "Gola curta e punhos canelados",
  "Caimento slim com mangas raglan, comprimento levemente cropped", "Composicao: 67% viscose, 29% seda, 4% poliamida", "Made in Italy"],
 "Ann Demeulemeester Arya Velvet Bomber Jacket Preto",
 "Bomber Ann Demeulemeester Arya em veludo com bordado paisley e botoes prateados. Original, importado, ate 12x na Stivali.",
 0.9)

add("Virva Straight Tailored Coat", "Black", 3213, [38,40],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO11-L-LT137-099_10.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO11-L-LT137-099_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO11-L-LT137-099_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO11-L-LT137-099_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO11-L-LT137-099_4.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO11-L-LT137-099_5.jpg"],
 "O casaco reto Virva da Ann Demeulemeester e confeccionado em couro de cordeiro, com textura lisa e aspecto sofisticado. Tem fechamento single-breasted com dois botoes, gola de lapela entalhada e bolsos com aba.",
 ["Couro de cordeiro de textura lisa", "Fechamento single-breasted com dois botoes", "Gola de lapela entalhada",
  "Bolsos com aba", "Composicao: 100% couro de cordeiro", "Made in Italy"],
 "Ann Demeulemeester Virva Straight Tailored Coat Preto",
 "Casaco reto Ann Demeulemeester Virva em couro de cordeiro, lapela entalhada. Original, importado, ate 12x na Stivali.",
 2.2)

add("Aldina High Comfort Pick Lapel Coat", "Black", 1990, [38,42],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-099_10.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-099_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-099_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-099_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO27-FA510-099_4.jpg"],
 "O casaco Aldina da Ann Demeulemeester e confeccionado em mistura de la, com lapelas largas e fechamento por tres botoes. Tem bolsos com aba e silhueta estruturada, para um caimento elegante e de alto conforto.",
 ["Mistura de la", "Lapelas largas", "Fechamento por tres botoes",
  "Bolsos com aba, silhueta estruturada", "Composicao: 75% la, 25% poliamida", "Made in Italy"],
 "Ann Demeulemeester Aldina Pick Lapel Coat Preto",
 "Casaco Ann Demeulemeester Aldina em la, lapelas largas e tres botoes. Original, importado, ate 12x na Stivali.",
 1.8)

add("Reppa Draped Trench Coat", "Black", 1074, [40],
 ["https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO49-FA709-099_10.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO49-FA709-099_1.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO49-FA709-099_3.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO49-FA709-099_2.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO49-FA709-099_4.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO49-FA709-099_6.jpg",
  "https://cdn.shopify.com/s/files/1/0785/9257/3713/files/2620-W-CO49-FA709-099_5.jpg"],
 "O trench coat Reppa da Ann Demeulemeester e confeccionado em algodao, com frente drapeada e detalhe de argola e alca em metal. Tem gola larga e punhos com cinto, para um caimento fluido e marcante.",
 ["Algodao com frente drapeada", "Detalhe de argola e alca em metal", "Gola larga",
  "Punhos com cinto", "Composicao: 100% algodao", "Made in Italy"],
 "Ann Demeulemeester Reppa Draped Trench Coat Preto",
 "Trench coat Ann Demeulemeester Reppa em algodao com frente drapeada e argola metalica. Original, importado, ate 12x na Stivali.",
 1.3)

with open("ann_jaquetas.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("Total:", len(out))
for p in out:
    print(f"  R$ {int(p['price_brl']):>6} | {p['sizes']} | {p['name']}")
