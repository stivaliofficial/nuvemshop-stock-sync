# -*- coding: utf-8 -*-
"""ARC'TERYX - Mais Vendidos Masculino (cat 42231035).
Todas jaquetas -> formula EUR*6.5+3997, preco arredondado terminando em 7.
1 anuncio por modelo com TODAS as cores (foto packshot Front-View por cor; robo noturno deixa
fundo branco). Tamanhos letra -> PT (PP/P/M/G/GG/2GG/3GG). add_category_if_exists: se o produto
ja existe (criado antes na categoria do tipo), apenas ADICIONA a categoria Mais Vendidos."""
import json
from decimal import Decimal
CAT = 42231035
B = "https://images.arcteryx.com/details/1350x1710/"
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
def preco(eur): return round7(float(Decimal(str(eur)) * Decimal("6.5") + Decimal(3997)))
SIZEMAP = {"XS": "PP", "S": "P", "M": "M", "L": "G", "XL": "GG", "XXL": "2GG", "XXXL": "3GG"}

# (name, priceEUR, sizes, "cor::arquivo;cor::arquivo") - copiados verbatim do site
DATA = [
("Macai Down Jacket",1100,"XS/S/M/L/XL/XXL","Ultima::F26-X000010942-Macai-Down-Jacket-Ultima-Front-View.jpg;Black::F26-X000010942-Macai-Down-Jacket-Black-Front-View.jpg;Dark Jade / Mongoose::F26-X000010942-Macai-Down-Jacket-Dark-Jade-Mongoose-Front-View.jpg"),
("Beta AR Jacket",650,"XS/S/M/L/XL/XXL/XXXL","Black::F26-X000011062-Beta-AR-Jacket-Black-Front-View.jpg;Cloud / Void::F26-X000011062-Beta-AR-Jacket-Cloud-Void-Front-View.jpg;Dark Jade / Mongoose::F26-X000011062-Beta-AR-Jacket-Dark-Jade-Mongoose-Front-View.jpg;Rune / Sea Salt::F26-X000011062-Beta-AR-Jacket-Rune-Sea-Salt-Front-View.jpg;Nucleus / Larch::F26-X000011062-Beta-AR-Jacket-Nucleus-Larch-Front-View.jpg;Dk Stratus / Stratus::F26-X000011062-Beta-AR-Jacket-Dk-Stratus-Stratus-Front-View.jpg"),
("Gamma MX Hoody",400,"XS/S/M/L/XL/XXL","Black Sapphire II::F26-X000008485-Gamma-MX-Hoody-Black-Sapphire-II-Front-View.jpg;Black::F26-X000008485-Gamma-MX-Hoody-Black-Front-View.jpg;Night Shade::F26-X000008485-Gamma-MX-Hoody-Night-Shade-Front-View.jpg;Cloud::F26-X000008485-Gamma-MX-Hoody-Cloud-Front-View.jpg"),
("Beta Jacket",400,"XS/S/M/L/XL/XXL/XXXL","Black Sapphire::F26-X000010878-Beta-Jacket-Black-Sapphire-Front-View.jpg;Black::F26-X000010878-Beta-Jacket-Black-Front-View.jpg;Night Shade::F26-X000010868-Beta-Jacket-Night-Shade-Front-View.jpg;Mongoose::F26-X000010878-Beta-Jacket-Mongoose-Front-View.jpg;Vitality::F26-X000010878-Beta-Jacket-Vitality-Front-View.jpg"),
("Atom Hoody",280,"XS/S/M/L/XL/XXL/XXXL","Solitude::F26-X000009556-Atom-Hoody-Solitude-Front-View.jpg;Black::F26-X000009556-Atom-Hoody-Black-Front-View.jpg;Stratus::F26-X000009556-Atom-Hoody-Stratus-Front-View.jpg;Mongoose / Bracken::F26-X000009556-Atom-Hoody-Mongoose-Bracken-Front-View.jpg;Aquaculture::F26-X000009556-Atom-Hoody-Aquaculture-Front-View.jpg;Larch::F26-X000009556-Atom-Hoody-Larch-Front-View.jpg;Night Shade::F26-X000009556-Atom-Hoody-Night-Shade-Front-View.jpg;Black Sapphire::F26-X000009556-Atom-Hoody-Black-Sapphire-Front-View.jpg"),
("Beta SV Jacket",800,"XS/S/M/L/XL/XXL/XXXL","Ultima::F26-X000011003-Beta-SV-Jacket-Ultima-Front-View.jpg;Black::F26-X000011022-Beta-SV-Jacket-Black-Front-View.jpg;Dark Jade::F26-X000011022-Beta-SV-Jacket-Dark-Jade-Front-View.jpg"),
("Cerium Vest",300,"XS/S/M/L/XL/XXL","Ultima::F26-X000010531-Cerium-Vest-Ultima-Front-View.jpg;Black::F26-X000010531-Cerium-Vest-Black-Front-View.jpg;Black Sapphire::F26-X000010531-Cerium-Vest-Black-Sapphire-Front-View.jpg"),
("Alpha SV Jacket",900,"XS/S/M/L/XL/XXL","Larch::F26-X000009899-Alpha-SV-Jacket-Larch-Front-View.jpg;24K Black::F26-X000009899-Alpha-SV-Jacket-24K-Black-Front-View.jpg;Dark Jade::F26-X000009899-Alpha-SV-Jacket-Dark-Jade-Front-View.jpg;Aquaculture AC::F26-X000009899-Alpha-SV-Jacket-Aquaculture-AC-Front-View.jpg"),
("Cerium Hoody",400,"XS/S/M/L/XL/XXL/XXXL","Dark Jade::F26-X000010521-Cerium-Hoody-Dark-Jade-Front-View.jpg;Larch::F26-X000010521-Cerium-Hoody-Larch-Front-View.jpg;Black Sapphire::F26-X000010521-Cerium-Hoody-Black-Sapphire-Front-View.jpg;Mongoose::F26-X000010521-Cerium-Hoody-Mongoose-Front-View.jpg;Aquaculture::F26-X000010521-Cerium-Hoody-Aquaculture-Front-View.jpg;Black::F26-X000010521-Cerium-Hoody-Black-Front-View.jpg"),
("Atom Jacket",260,"XS/S/M/L/XL/XXL","Black::F26-X000009561-Atom-Jacket-Black-Front-View.jpg;Black Sapphire::S26-X000009561-Atom-Jacket-Black-Sapphire-Front-View.jpg;Stratus::F26-X000009561-Atom-Jacket-Stratus-Front-View.jpg;Bracken::F26-X000009561-Atom-Jacket-Bracken-Front-View.jpg;Solitude::F26-X000009561-Atom-Jacket-Solitude-Front-View.jpg"),
("Cerium Jacket",380,"XS/S/M/L/XL/XXL","Black Sapphire::F26-X000010579-Cerium-Jacket-Black-Sapphire-Front-View.jpg;Black::F26-X000010579-Cerium-Jacket-Black-Front-View.jpg;Aquaculture::F26-X000010579-Cerium-Jacket-Aquaculture-Front-View.jpg;Mongoose::F26-X000010579-Cerium-Jacket-Mongoose-Front-View.jpg;Larch::F26-X000010579-Cerium-Jacket-Larch-Front-View.jpg"),
("Konseal Insulated Jacket",320,"XS/S/M/L/XL/XXL","Sea Salt::F26-X000010656-Konseal-Insulated-Jacket-Sea-Salt-Front-View.jpg;Black Sapphire::F26-X000010656-Konseal-Insulated-Jacket-Black-Sapphire-Front-View.jpg;Dark Jade::F26-X000010656-Konseal-Insulated-Jacket-Dark-Jade-Front-View.jpg"),
("Therme Insulated Jacket",750,"XS/S/M/L/XL/XXL","Dark Jade::F26-X000010894-Therme-Insulated-Jacket-Dark-Jade-Front-View.jpg;Black::F26-X000010894-Therme-Insulated-Jacket-Black-Front-View.jpg"),
("Proton Hoody",330,"XS/S/M/L/XL/XXL","Ultima::F26-X000008436-Proton-Hoody-Ultima-Front-View.jpg;Black::F26-X000008436-Proton-Hoody-Black-Front-View.jpg;Aquaculture / Stratus::F26-X000008436-Proton-Hoody-Aquaculture-Stratus-Front-View.jpg;Dark Jade / Mongoose::F26-X000008436-Proton-Hoody-Dark-Jade-Mongoose-Front-View.jpg;Rune / Sea Salt::F26-X000008436-Proton-Hoody-Rune-Sea-Salt-Front-View.jpg"),
("Gamma MX Jacket",350,"XS/S/M/L/XL/XXL","Sea Salt::F26-X000008486-Gamma-MX-Jacket-Sea-Salt-Front-View.jpg;Dark Jade::F26-X000008486-Gamma-MX-Jacket-Dark-Jade-Front-View.jpg;Black::F26-X000008486-Gamma-MX-Jacket-Black-Front-View.jpg"),
("Gamma Lightweight Hoody",260,"XS/S/M/L/XL/XXL","Dark Jade::F26-X000010895-Gamma-Lightweight-Hoody-Dark-Jade-Front-View.jpg;Black::F26-X000010895-Gamma-Lightweight-Hoody-Black-Front-View.jpg;Sea Salt::F26-X000010895-Gamma-Lightweight-Hoody-Sea-Salt-Front-View.jpg"),
("Gamma Jacket",280,"XS/S/M/L/XL/XXL","Mongoose::F26-X000010940-Gamma-Jacket-Mongoose-Front-View.jpg;Rune::F26-X000010940-Gamma-Jacket-Rune-Front-View.jpg;Black::F26-X000010940-Gamma-Jacket-Black-Front-View.jpg"),
("Norvan Jacket",450,"XS/S/M/L/XL/XXL","Solitude / Stratus::F26-X000009571-Norvan-Jacket-Solitude-Stratus-Front-View.jpg;Blurple / Blk Sapphire::F26-X000009571-Norvan-Jacket-Blurple-Blk-Sapphire-Front-View.jpg;Black::F26-X000009571-Norvan-Jacket-Black-Front-View.jpg"),
("Beta Insulated Jacket",750,"XS/S/M/L/XL/XXL","Black::F26-X000010866-Beta-Insulated-Jacket-Black-Front-View.jpg;Mongoose::F26-X000010866-Beta-Insulated-Jacket-Mongoose-Front-View.jpg;Stratus / Dk Stratus::F26-X000010866-Beta-Insulated-Jacket-Stratus-Dk-Stratus-Front-View.jpg"),
("Squamish Hoody",200,"XS/S/M/L/XL/XXL","Black::F26-X000010276-Squamish-Hoody-Black-Front-View.jpg;Blurple::F26-X000010276-Squamish-Hoody-Blurple-Front-View.jpg;Aquaculture::F26-X000010276-Squamish-Hoody-Aquaculture-Front-View.jpg"),
("Atom SV Jacket",300,"XS/S/M/L/XL/XXL","Black::F26-X000009901-Atom-SV-Jacket-Black-Front-View.jpg;Bracken::F26-X000009901-Atom-SV-Jacket-Bracken-Front-View.jpg;Black Sapphire::F26-X000009901-Atom-SV-Jacket-Black-Sapphire-Front-View.jpg;Blurple::F26-X000009901-Atom-SV-Jacket-Blurple-Front-View.jpg"),
("Beta SL Jacket",500,"XS/S/M/L/XL/XXL","Dark Jade::F26-X000010854-Beta-SL-Jacket-Dark-Jade-Front-View.jpg;Cloud::F26-X000010854-Beta-SL-Jacket-Cloud-Front-View.jpg;Black::F26-X000010854-Beta-SL-Jacket-Black-Front-View.jpg;Nucleus::F26-X000010854-Beta-SL-Jacket-Nucleus-Front-View.jpg"),
("Thorium Hoody",500,"XS/S/M/L/XL/XXL","Sea Salt::F26-X000010657-Thorium-Hoody-Sea-Salt-Front-View.jpg;Bracken::F26-X000010657-Thorium-Hoody-Bracken-Front-View.jpg;Blurple::F26-X000010657-Thorium-Hoody-Blurple-Front-View.jpg;Black::F26-X000010657-Thorium-Hoody-Black-Front-View.jpg"),
("Atom SV Hoody",320,"XS/S/M/L/XL/XXL","Black::F26-X000009902-Atom-SV-Hoody-Black-Front-View.jpg;Cloud::F26-X000009902-Atom-SV-Hoody-Cloud-Front-View.jpg;Blurple::F26-X000009902-Atom-SV-Hoody-Blurple-Front-View.jpg;Bracken::F26-X000009902-Atom-SV-Hoody-Bracken-Front-View.jpg;Sea Salt::F26-X000009902-Atom-SV-Hoody-Sea-Salt-Front-View.jpg"),
]

def tipo_desc(name):
    n = name.lower()
    if "macai" in n: return ("Jaqueta de pluma (down) para frio intenso", "Isolamento de pluma de alta performance e acabamento premium para o frio.")
    if "cerium" in n: return ("Pluma (down) ultraleve", "Isolamento de pluma leve e altamente compressivel, ideal como camada termica.")
    if "thorium" in n: return ("Pluma (down) com reforcos", "Pluma nas areas centrais e isolamento sintetico nas zonas de atrito.")
    if "atom" in n or "proton" in n or "konseal" in n or "therme" in n or "beta insulated" in n:
        return ("Isolamento sintetico", "Isolamento sintetico leve e respiravel, otimo para uso ativo e como camada intermediaria.")
    if "alpha" in n: return ("Hardshell GORE-TEX Pro", "Impermeavel e respiravel para alpinismo severo, com costuras seladas.")
    if "beta" in n: return ("Hardshell GORE-TEX", "Impermeavel, corta-vento e respiravel, com costuras seladas para montanha e chuva.")
    if "gamma" in n: return ("Softshell", "Tecido softshell resistente ao vento e a abrasao, respiravel e com elasticidade.")
    if "squamish" in n: return ("Windshell ultraleve", "Corta-vento ultraleve e compactavel para dias de vento e atividades rapidas.")
    if "norvan" in n: return ("Impermeavel ultraleve", "Protecao impermeavel minimalista para trail running e corridas na montanha.")
    return ("Jaqueta tecnica", "Desempenho tecnico e acabamento premium Arc'teryx.")

out = []
for name, eur, sizes_str, colors_str in DATA:
    PR = preco(eur)
    sizes = [SIZEMAP[s] for s in sizes_str.split("/")]
    colors = [(c.split("::")[0].strip(), c.split("::")[1].strip()) for c in colors_str.split(";")]
    cvs = [{"cor": cor, "price_brl": PR, "img": B + f, "sizes": sizes} for cor, f in colors]
    tipo, detalhe = tipo_desc(name)
    cores_txt = ", ".join(c for c, _ in colors)
    desc = f"{name} da Arc'teryx. {detalhe} Escolha a cor e o tamanho. Disponivel em {len(colors)} cores: {cores_txt}."
    out.append({
        "name": "ARC'TERYX " + name.upper(), "brand": "Arc'teryx", "marca_header": "ARC'TERYX", "secao": "DETALHES",
        "color": f"{len(colors)} cores", "price_brl": PR,
        "variant_attr": "Cor", "variant_attr2": "Tamanho", "single_attr": False,
        "color_variants": cvs,
        "descricao": desc,
        "caimento_material": [tipo, detalhe, f"{len(colors)} cores disponiveis", "Produto 100% original Arc'teryx"],
        "seo_title": (name + " - Arc'teryx")[:70],
        "seo_description": (f"{name} da Arc'teryx ({tipo}). {len(colors)} cores. Original, importado, ate 12x na Stivali.")[:160],
        "tags": ["arcteryx", "jaqueta", "mais vendidos", "masculino"],
        "sizes": sizes, "category_id": CAT, "add_category_if_exists": True, "weight": 0.7, "stock": 2,
    })

json.dump(out, open("/home/claude/nuvemshop-stock-sync/arcteryx_bs_masculino.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(out)} anuncios | cat {CAT} | add_category_if_exists=True")
for p in out:
    print(f"  R$ {p['price_brl']:>8.0f} | {len(p['color_variants'])} cores | {len(p['sizes'])} tam | {p['name']}")
