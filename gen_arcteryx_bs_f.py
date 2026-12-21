# -*- coding: utf-8 -*-
"""ARC'TERYX - Mais Vendidos Feminino (cat 42235327). Igual ao masculino, com marcador WOMEN'S
em todos os titulos (evita colisao de nome com os modelos masculinos / add_category no produto errado).
Formula EUR*6.5+3997, preco em 7. Packshot Front-View por cor. Tamanhos letra -> PT."""
import json
from decimal import Decimal
CAT = 42235327
B = "https://images.arcteryx.com/details/1350x1710/"
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
def preco(eur): return round7(float(Decimal(str(eur)) * Decimal("6.5") + Decimal(3997)))
SIZEMAP = {"XXS": "XPP", "XS": "PP", "S": "P", "M": "M", "L": "G", "XL": "GG", "XXL": "2GG", "XXXL": "3GG"}

DATA = [
("Patera Parka",800,"XXS/XS/S/M/L/XL/XXL","Dark Jade::F26-X000009949-Patera-Parka-Dark-Jade-Women-s-Front-View.jpg;Mongoose::F26-X000009949-Patera-Parka-Mongoose-Women-s-Front-View.jpg;Black::F26-X000009949-Patera-Parka-Black-Women-s-Front-View.jpg"),
("Beta AR Jacket",650,"XXS/XS/S/M/L/XL/XXL","Kasumi / Moonstone::F26-X000009863-Beta-AR-Jacket-Kasumi-Moonstone-Women-s-Front-View.jpg;Black::F26-X000009863-Beta-AR-Jacket-Black-Women-s-Front-View.jpg;Renegade / Lt Renegade::F26-X000009863-Beta-AR-Jacket-Renegade-Lt-Renegade-Women-s-Front-View.jpg;Mongoose::F26-X000009863-Beta-AR-Jacket-Mongoose-Women-s-Front-View.jpg;Dk Shincha::F26-X000009863-Beta-AR-Jacket-Dk-Shincha-Women-s-Front-View.jpg"),
("Gamma MX Hoody",400,"XXS/XS/S/M/L/XL/XXL","Mistline::F26-X000009456-Gamma-MX-Hoody-Mistline-Women-s-Front-View.jpg;Arctic Silk::F26-X000009456-Gamma-MX-Hoody-Arctic-Silk-Women-s-Front-View.jpg;Renegade / Rocket::F26-X000009456-Gamma-MX-Hoody-Renegade-Rocket-Women-s-Front-View.jpg;Black::F26-X000009456-Gamma-MX-Hoody-Black-Women-s-Front-View.jpg;Alpine Rose::F26-X000009456-Gamma-MX-Hoody-Alpine-Rose-Women-s-Front-View.jpg;Mongoose::F26-X000009456-Gamma-MX-Hoody-Mongoose-Women-s-Front-View.jpg;Blurple::F26-X000009456-Gamma-MX-Hoody-Blurple-Women-s-Front-View.jpg"),
("Atom Hoody",280,"XXS/XS/S/M/L/XL/XXL","Arctic Silk II::F26-X000009452-Atom-Hoody-Arctic-Silk-II-Women-s-Front-View.jpg;Mistline::F26-X000009452-Atom-Hoody-Mistline-Women-s-Front-View.jpg;Bracken::F26-X000009452-Atom-Hoody-Bracken-Women-s-Front-View.jpg;Larch::F26-X000009452-Atom-Hoody-Larch-Women-s-Front-View.jpg;Alpine Rose::F26-X000009452-Atom-Hoody-Alpine-Rose-Women-s-Front-View.jpg;Black::F26-X000009452-Atom-Hoody-Black-Women-s-Front-View.jpg"),
("Gamma Hoody",300,"XXS/XS/S/M/L/XL/XXL","Lt Renegade::F26-X000010561-Gamma-Hoody-Lt-Renegade-Women-s-Front-View.jpg;Alpine Rose::F26-X000010561-Gamma-Hoody-Alpine-Rose-Women-s-Front-View.jpg;Kasumi::F26-X000010561-Gamma-Hoody-Kasumi-Women-s-Front-View.jpg;Black::F26-X000010561-Gamma-Hoody-Black-Women-s-Front-View.jpg;Bracken::F26-X000010561-Gamma-Hoody-Bracken-Women-s-Front-View.jpg"),
("Squamish Hoody",200,"XXS/XS/S/M/L/XL/XXL","Lt Renegade::F26-X000010268-Squamish-Hoody-Lt-Renegade-Women-s-Front-View.jpg;Mongoose::F26-X000010268-Squamish-Hoody-Mongoose-Women-s-Front-View.jpg;Kasumi::F26-X000010268-Squamish-Hoody-Kasumi-Women-s-Front-View.jpg;Blurple::F26-X000010268-Squamish-Hoody-Blurple-Women-s-Front-View.jpg;Black::F26-X000010268-Squamish-Hoody-Black-Women-s-Front-View.jpg;Alpine Rose::S26-X000010268-Squamish-Hoody-Alpine-Rose-Women-s-Front-View.jpg"),
("Cerium SV Vest",350,"XXS/XS/S/M/L/XL/XXL","Black::F26-X000008532-Cerium-SV-Vest-Black-Women-s-Front-View.jpg;Dark Jade::F26-X000008532-Cerium-SV-Vest-Dark-Jade-Women-s-Front-View.jpg"),
("Cerium Vest",300,"XXS/XS/S/M/L/XL/XXL","Bracken::F26-X000010556-Cerium-Vest-Bracken-Women-s-Front-View.jpg;Blurple::F26-X000010556-Cerium-Vest-Blurple-Women-s-Front-View.jpg;Black::F26-X000010556-Cerium-Vest-Black-Women-s-Front-View.jpg"),
("Beta SL Jacket",500,"XXS/XS/S/M/L/XL/XXL","Kasumi::F26-X000010881-Beta-SL-Jacket-Kasumi-Women-s-Front-View.jpg;Renegade::F26-X000010881-Beta-SL-Jacket-Renegade-Women-s-Front-View.jpg;Black::F26-X000010881-Beta-SL-Jacket-Black-Women-s-Front-View.jpg"),
("Cerium Hoody",400,"XXS/XS/S/M/L/XL/XXL","Mongoose::F26-X000010554-Cerium-Hoody-Mongoose-Women-s-Front-View.jpg;Mistline::F26-X000010554-Cerium-Hoody-Mistline-Women-s-Front-View.jpg;Black::F26-X000010554-Cerium-Hoody-Black-Women-s-Front-View.jpg;Blurple::F26-X000010554-Cerium-Hoody-Blurple-Women-s-Front-View.jpg"),
("Elec Insulated Jacket",280,"XXS/XS/S/M/L/XL/XXL","Black::F26-X000009512-Elec-Insulated-Jacket-Black-Women-s-Front-View.jpg"),
("Beta Jacket",400,"XXS/XS/S/M/L/XL/XXL","Blurple::F26-X000010869-Beta-Jacket-Blurple-Women-s-Front-View.jpg;Mistline::F26-X000010869-Beta-Jacket-Mistline-Women-s-Front-View.jpg;Alpine Rose II::F26-X000010869-Beta-Jacket-Alpine-Rose-II-Women-s-Front-View.jpg;Black::F26-X000010869-Beta-Jacket-Black-Women-s-Front-View.jpg;Lt Renegade::F26-X000010869-Beta-Jacket-Lt-Renegade-Women-s-Front-View.jpg;Mongoose::F26-X000010869-Beta-Jacket-Mongoose-Women-s-Front-View.jpg"),
("Atom SL Hoody",260,"XXS/XS/S/M/L/XL/XXL","Kasumi::F26-X000009511-Atom-SL-Hoody-Kasumi-Women-s-Front-View.jpg;Black::F26-X000009511-Atom-SL-Hoody-Black-Women-s-Front-View.jpg"),
("Thorium Vest",350,"XXS/XS/S/M/L/XL/XXL","Kasumi::F26-X000010547-Thorium-Vest-Kasumi-Women-s-Front-View.jpg;Black II::F26-X000010547-Thorium-Vest-Black-II-Women-s-Front-View.jpg"),
("Norvan Jacket",450,"XXS/XS/S/M/L/XL/XXL","Black::F26-X000009469-Norvan-Jacket-Black-Women-s-Front-View.jpg;Mongoose::F26-X000009469-Norvan-Jacket-Mongoose-Women-s-Front-View.jpg"),
("Squamish Jacket",180,"XXS/XS/S/M/L/XL/XXL","Dark Jade::F26-X000010269-Squamish-Jacket-Dark-Jade-Women-s-Front-View.jpg;Black::F26-X000010269-Squamish-Jacket-Black-Women-s-Front-View.jpg;Lt Renegade::F26-X000010269-Squamish-Jacket-Lt-Renegade-Women-s-Front-View.jpg"),
("Gamma Lightweight Hoody",260,"XXS/XS/S/M/L/XL/XXL","Black::F26-X000010924-Gamma-Lightweight-Hoody-Black-Women-s-Front-View.jpg;Atmos/Solitude::F26-X000010924-Gamma-Lightweight-Hoody-Atmos-Solitude-Women-s-Front-View.jpg;Dark Jade::F26-X000010924-Gamma-Lightweight-Hoody-Dark-Jade-Women-s-Front-View.jpg"),
("Proton Heavyweight Hoody",380,"XS/S/M/L/XL/XXL","Black::F26-X000010588-Proton-Heavyweight-Hoody-Black-Women-s-Front-View.jpg;Blurple::F26-X000010588-Proton-Heavyweight-Hoody-Blurple-Women-s-Front-View.jpg;Sea Salt::F26-X000010588-Proton-Heavyweight-Hoody-Sea-Salt-Women-s-Front-View.jpg"),
("Atom Jacket",260,"XXS/XS/S/M/L/XL/XXL","Alpine Rose::F26-X000009855-Atom-Jacket-Alpine-Rose-Women-s-Front-View.jpg;Black::F26-X000009855-Atom-Jacket-Black-Women-s-Front-View.jpg;Arctic Silk II::F26-X000009855-Atom-Jacket-Arctic-Silk-II-Women-s-Front-View.jpg"),
("Cerium Jacket",380,"XXS/XS/S/M/L/XL/XXL","Shincha::F26-X000010584-Cerium-Jacket-Shincha-Women-s-Front-View.jpg;Black II::F26-X000010584-Cerium-Jacket-Black-II-Women-s-Front-View.jpg"),
("Thorium Jacket",450,"XXS/XS/S/M/L/XL/XXL","Black II::F26-X000010546-Thorium-Jacket-Black-II-Women-s-Front-View.jpg;Sea Salt::F26-X000010546-Thorium-Jacket-Sea-Salt-Women-s-Front-View.jpg;Kasumi::F26-X000010546-Thorium-Jacket-Kasumi-Women-s-Front-View.jpg"),
("Altira Insulated Cropped Jacket",700,"XXS/XS/S/M/L/XL/XXL","Arctic Silk::F26-X000010747-Altira-Insulated-Cropped-Jacket-Arctic-Silk-Women-s-Front-View.jpg;Dark Jade::F26-X000010747-Altira-Insulated-Cropped-Jacket-Dark-Jade-Women-s-Front-View.jpg;Black::F26-X000010747-Altira-Insulated-Cropped-Jacket-Black-Women-s-Front-View.jpg"),
("Beta SV Jacket",800,"XXS/XS/S/M/L/XL/XXL","Dark Jade::F26-X000011013-Beta-SV-Jacket-Dark-Jade-Women-s-Front-View.jpg;Black::F26-X000011013-Beta-SV-Jacket-Black-Women-s-Front-View.jpg;Blurple::F26-X000011013-Beta-SV-Jacket-Blurple-Women-s-Front-View.jpg"),
("Alpha SV Jacket",900,"XXS/XS/S/M/L/XL/XXL","Lt Renegade::F26-X000009990-Alpha-SV-Jacket-Lt-Renegade-Women-s-Front-View.jpg;Black::F26-X000009990-Alpha-SV-Jacket-Black-Women-s-Front-View.jpg"),
("Altira Cropped Jacket",650,"XXS/XS/S/M/L/XL/XXL","Black::F26-X000010094-Altira-Cropped-Jacket-Black-Women-s-Front-View.jpg;Rune::F26-X000010094-Altira-Cropped-Jacket-Rune-Women-s-Front-View.jpg;Kasumi::F26-X000010094-Altira-Cropped-Jacket-Kasumi-Women-s-Front-View.jpg"),
("Proton Hoody",330,"XXS/XS/S/M/L/XL/XXL","Lt Renegade::F26-X000009095-Proton-Hoody-Lt-Renegade-Women-s-Front-View.jpg;Black::F26-X000009095-Proton-Hoody-Black-Women-s-Front-View.jpg;Shincha::F26-X000009095-Proton-Hoody-Shincha-Women-s-Front-View.jpg;Kasumi::F26-X000009095-Proton-Hoody-Kasumi-Women-s-Front-View.jpg"),
("Gamma Jacket",280,"XXS/XS/S/M/L/XL/XXL","Black::F26-X000010378-Gamma-Jacket-Black-Women-s-Front-View.jpg;Arctic Silk::F26-X000010378-Gamma-Jacket-Arctic-Silk-Women-s-Front-View.jpg"),
]

def tipo_desc(name):
    n = name.lower()
    if "patera" in n: return ("Parka de pluma (down) para frio intenso", "Parka com isolamento de pluma e protecao contra o frio, com acabamento premium.")
    if "altira" in n and "insulated" in n: return ("Jaqueta cropped com isolamento sintetico", "Modelo cropped com isolamento sintetico leve, caimento moderno.")
    if "altira" in n: return ("Jaqueta cropped hardshell GORE-TEX", "Modelo cropped impermeavel e respiravel, com costuras seladas.")
    if "cerium" in n: return ("Pluma (down) ultraleve", "Isolamento de pluma leve e altamente compressivel, ideal como camada termica.")
    if "thorium" in n: return ("Pluma (down) com reforcos", "Pluma nas areas centrais e isolamento sintetico nas zonas de atrito.")
    if "atom" in n or "proton" in n or "elec" in n or "beta insulated" in n:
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
    desc = f"{name} (feminino) da Arc'teryx. {detalhe} Escolha a cor e o tamanho. Disponivel em {len(colors)} cores: {cores_txt}."
    out.append({
        "name": "ARC'TERYX " + name.upper() + " WOMEN'S", "brand": "Arc'teryx", "marca_header": "ARC'TERYX", "secao": "DETALHES",
        "color": f"{len(colors)} cores", "price_brl": PR,
        "variant_attr": "Cor", "variant_attr2": "Tamanho", "single_attr": False,
        "color_variants": cvs,
        "descricao": desc,
        "caimento_material": [tipo, detalhe, f"{len(colors)} cores disponiveis", "Produto 100% original Arc'teryx"],
        "seo_title": (name + " Women's - Arc'teryx")[:70],
        "seo_description": (f"{name} feminino da Arc'teryx ({tipo}). {len(colors)} cores. Original, importado, ate 12x na Stivali.")[:160],
        "tags": ["arcteryx", "jaqueta", "mais vendidos", "feminino"],
        "sizes": sizes, "category_id": CAT, "add_category_if_exists": True, "weight": 0.7, "stock": 2,
    })

json.dump(out, open("/home/claude/nuvemshop-stock-sync/arcteryx_bs_feminino.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(out)} anuncios | cat {CAT} | WOMEN'S | end-7:{all(int(p['price_brl'])%10==7 for p in out)} | cores:{sum(len(p['color_variants']) for p in out)}")
