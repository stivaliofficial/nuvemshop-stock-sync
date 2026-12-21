# -*- coding: utf-8 -*-
"""NEW ROCK - New Arrivals 1a pagina (cat 37387226). 28 calcados (botas).
Formula EUR*6.5+3900, preco terminando em 7. Numeracao EU->BR padrao (EU-2). Descricao PT 3a pessoa,
todas as fotos do anuncio."""
import json
from decimal import Decimal
CAT = 37387226
BASE = "https://cdn.shopify.com/s/files/1/0972/9995/6094/files/"
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
def preco(eur): return round7(float(Decimal(str(eur)) * Decimal("6.5") + Decimal(3900)))

TIPO = {"A": "bota de cano curto", "B": "bota", "H": "bota de cano alto", "S": "sapato"}
FEAT = {"west": "Inspiracao western autentica, com construcao duravel e confortavel.",
        "mili": "Design militar com o DNA original da New Rock, unindo o estilo gotico e o metalico.",
        "goth": "Une o estilo gotico e o metalico que consagraram a New Rock.",
        "-": ""}
MAT = {"L": "Em couro legitimo.", "S": "Em material sintetico de alta qualidade."}

# (handle, cents, tipo, colecao, material, feature, sizesEU, nimg)
DATA = [
("m-wst087-c4",20700,"A","WEST","L","west","39/40/41/42/43/44/45/46/47",8),
("m-106gx-c1",36200,"A","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-mili083cctg-c1",29400,"A","METALLIC","L","mili","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-overztank002g-c1",34300,"A","METALLIC","L","mili","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-overztank106g-c1",35000,"A","WALL","L","-","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-106n2-c1",32100,"A","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",1),
("m-120n2-c1",31800,"A","WALL","L","-","36/37/38/39/40/41/42/43/44/45/46/47",1),
("m-mili083cct3-c1",27200,"A","METALLIC","L","mili","36/37/38/39/40/41/42/43/44/45/46/47",1),
("m-373g-c1",38500,"B","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",1),
("m-373-c471",35600,"B","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-373-c472",36900,"B","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-373-c473",36900,"B","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-373-c474",36900,"B","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-373-c470",35400,"B","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-mr010-c4",26100,"A","MOTOROCK","L","-","40/41/42/43/44/45/46/47",8),
("m-7953-c59",19275,"A","WEST","L","west","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-776-c10",27000,"A","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47/48",8),
("m-met065-c4",35700,"A","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-1482-c10",26500,"B","COMFORT","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-8133-s3",13575,"S","ABS","L","-","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-373-s40",27675,"B","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47/48",0),
("m-314-c13",53600,"H","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-235-c22",54500,"H","METALLIC","S","goth","36/37/38/39/40/41/42/43/44/45/46",8),
("m-215-c48",30900,"A","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-1535-s1",47100,"B","METALLIC","L","goth","36/37/38/39/40/41/42/43/44/45/46/47/48",0),
("m-wst087p-c6",18675,"A","WEST","L","west","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-8133-s6",14475,"S","ABS","L","-","36/37/38/39/40/41/42/43/44/45/46/47",8),
("m-wst087-c5",19650,"A","WEST","L","west","39/40/41/42/43/44/45/46/47",8),
]

# imagens com nome com hash (nao seguem o padrao) - verbatim
EXC = {
"m-373-s40": [BASE+"M-373-S40_ba49b429-d670-456a-8f3f-c8c2468e8e1e.jpg",BASE+"M-373-S40_1.jpg",BASE+"M-373-S40_2.jpg",BASE+"M-373-S40_3.jpg",BASE+"M-373-S40_4.jpg",BASE+"M-373-S40_5.jpg",BASE+"M-373-S40_6_31c3bdca-fdc8-4488-872c-9a38317fcfb2.jpg",BASE+"M-373-S40_7.jpg"],
"m-1535-s1": [BASE+"M-1535-S1.jpg",BASE+"M-1535-S1_1_d0a07b04-dc97-4d77-a980-ce0438403027.jpg",BASE+"M-1535-S1_2.jpg",BASE+"M-1535-S1_3.jpg",BASE+"M-1535-S1_4.jpg",BASE+"M-1535-S1_5.jpg",BASE+"M-1535-S1_6.jpg",BASE+"M-1535-S1_7.jpg"],
}
def imgs_for(handle, code, n):
    if handle in EXC: return EXC[handle]
    out = [BASE + code + ".jpg"]
    for i in range(1, n): out.append(f"{BASE}{code}_{i}.jpg")
    return out

# handles marcados como MADE TO ORDER no site (selo grid-product__tag--made-to-order)
MTO = {"m-106gx-c1","m-mili083cctg-c1","m-overztank002g-c1","m-overztank106g-c1","m-106n2-c1",
       "m-120n2-c1","m-mili083cct3-c1","m-373g-c1","m-373-c471","m-373-c472","m-373-c473",
       "m-373-c474","m-373-c470","m-mr010-c4","m-776-c10","m-met065-c4","m-1482-c10",
       "m-314-c13","m-235-c22","m-215-c48","m-1535-s1"}

out = []
for handle, cents, tp, col, mat, feat, szeu, nimg in DATA:
    code = handle.upper()
    PR = preco(cents / 100.0)
    sizes = [str(int(s) - 2) for s in szeu.split("/")]  # EU-2 padrao
    tipo = TIPO[tp]
    desc = (f"A {tipo} {code} da colecao {col} da New Rock. {MAT[mat]} {FEAT[feat]} "
            f"Design punk e rock com a forca e o acabamento de uma New Rock original - moda e atitude com o poder extremo da marca.").replace("  ", " ")
    bullets = [f"{tipo.capitalize()} - colecao {col}", MAT[mat].rstrip('.'),
               "Design punk/rock original New Rock", "Produto 100% original New Rock"]
    eh_mto = handle in MTO
    if eh_mto:
        desc = "<strong>Pedido sob encomenda.</strong> " + desc
        bullets.insert(0, "<strong>Pedido sob encomenda (made to order)</strong>")
    out.append({
        "name": "NEW ROCK " + code, "brand": "New Rock", "marca_header": "NEW ROCK", "secao": "DETALHES",
        "color": "\u00danico", "price_brl": PR, "sizes": sizes,
        "images": imgs_for(handle, code, nimg), "imagens_por_url": True,
        "descricao": desc,
        "caimento_material": bullets,
        "seo_title": (f"New Rock {code} - {tipo}")[:70],
        "seo_description": (f"{tipo.capitalize()} New Rock {code}, colecao {col}. {MAT[mat].rstrip('.')}. Original, importado, ate 12x na Stivali.")[:160],
        "tags": ["new rock", "newrock", "botas", "novidades", "calcados"],
        "category_id": CAT, "weight": 0.9, "stock": 1,
    })

json.dump(out, open("/home/claude/nuvemshop-stock-sync/newrock_novidades.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(out)} anuncios | cat {CAT} | end-7:{all(int(p['price_brl'])%10==7 for p in out)}")
for p in out:
    print(f"  R$ {p['price_brl']:>7.0f} | {len(p['images'])} fotos | tam {p['sizes'][0]}-{p['sizes'][-1]} | {p['name']}")
