# -*- coding: utf-8 -*-
"""Gera balenciaga_botas.json p/ import_acne.py.
8 botas Balenciaga -> categoria Stivali 37386060.
Preco EUR*6.5+5900 (termina em 7). Numeracao BR = EU-2. Titulo BALENCIAGA <modelo EN> <cor EN> MAIUSCULO.
Descricao PT 3a pessoa (marca nao e da Stivali). Todas as fotos (DAM eCom)."""
import json
from decimal import Decimal, ROUND_HALF_UP

CAT = 37386060
ADD = 5900
DAM = "https://balenciaga.dam.kering.com/asset/{uuid}/eCom/{sku}_{v}.jpg"

def preco7(eur):
    base = Decimal(str(eur)) * Decimal("6.5") + Decimal(ADD)
    return int(((base - 7) / 10).quantize(Decimal("1"), ROUND_HALF_UP)) * 10 + 7

def imgs(sku, pairs):
    return [DAM.format(uuid=u, sku=sku, v=v) for (u, v) in pairs]

# cada produto: sku, modelo EN, cor EN (titulo), cor PT, eur, sizes EU, (desc PT), material PT, [imgs]
P = [
 {"sku":"873536WCIV34101","model":"Combat Strike Boot","cor_en":"Blue","cor_pt":"azul","eur":1190,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Couro de bezerro (calfskin) encerado",
  "desc":"Bota da linha Combat Strike da Balenciaga, que reinterpreta o calcado utilitario com proporcoes marcantes e atitude urbana. Em couro de bezerro encerado na cor azul, com bico extra arredondado, cadarco de 11 ilhoses, ziper interno, costuras aparentes, solado de borracha dentada robusto e acabamento worn-out (desgastado). Logo Balenciaga na frente e atras. Fabricada na Italia.",
  "imgs":[("6cd1efda-4649-470b-8d0f-65377cf9ce8c","F"),("b3bce62d-6c8e-423e-91b4-d0482fd31d1c","J"),("59e7155b-d6a5-4bc0-8d8a-ffaa8d45bdf4","I"),("d0c23cc2-c0d1-4ab2-924a-b3087928ca67","D"),("25f2f489-67cd-4b61-89ac-2b251736804f","A")]},
 {"sku":"A006QFWCG822290","model":"Combat Strike Winter Boot","cor_en":"Noce","cor_pt":"nogueira (noce)","eur":1190,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Couro de bezerro (calfskin)",
  "desc":"Bota de inverno da linha Combat Strike da Balenciaga, que reinterpreta o calcado utilitario com proporcoes marcantes e atitude urbana. Em couro na cor nogueira (noce), com bico extra arredondado, solado de borracha dentada robusto e acabamento worn-out (desgastado). Fabricada na Italia.",
  "imgs":[("31ce421e-44c2-4a03-a9b8-5831125f3364","F"),("c0fa50ee-f2e5-44da-8fc1-ed92388c9f16","J"),("799c90ac-35e5-423c-86ff-df0576792c63","D"),("dae652b9-0e51-46a7-a16b-b9a8cee267b2","E"),("a04d3e30-4aa7-433c-ad56-ef59fa196f79","A")]},
 {"sku":"A00DB0WCIL41081","model":"Cargo Lace-up Low Boot","cor_en":"Black","cor_pt":"preto","eur":1100,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Couro de bezerro granulado de curtimento vegetal",
  "desc":"Bota baixa Cargo com cadarco da Balenciaga, em couro de bezerro granulado de curtimento vegetal na cor preto. Modelo de inspiracao utilitaria, robusto e versatil. Fabricada na Italia.",
  "imgs":[("99cd367f-f6b3-4886-8e9d-77ead00a1108","F"),("bafa3dbc-7828-4450-bb6c-75f97654c894","J"),("26cae564-6575-4b47-ba86-ff62691c64ec","I"),("cf857f84-be46-450d-8d2e-358522f2b128","D"),("6b080fc2-325f-4325-b82b-ce100068e764","A")]},
 {"sku":"A00FXQWCIO11081","model":"Aviator Double Zip Boot","cor_en":"Black","cor_pt":"preto","eur":1350,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Couro de cabra (goatskin)",
  "desc":"Bota Aviator com dupla cremalheira (ziper duplo) da Balenciaga, em couro de cabra (goatskin) na cor preto. Modelo de cano medio com atitude utilitaria e acabamento refinado. Fabricada na Italia.",
  "imgs":[("49c328da-066c-4c07-97eb-b1be4b87c372","F"),("39d3225c-fc60-4123-92d9-ba94a9a0113e","J"),("37180e67-cd60-4cd4-84a3-4bcaa8a47949","I"),("f51a3840-6e90-4cd3-b2b1-9ba4c2826e6f","D"),("cec102e8-996a-4b57-958b-b3a43640f80d","A"),("fc568726-228b-4c84-96d6-da1d6a77d90d","G"),("74c3ce96-48a2-4f76-b66d-43de20b57847","H")]},
 {"sku":"873536WCB433281","model":"Combat Strike Boot","cor_en":"Olive","cor_pt":"verde oliva","eur":1190,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Couro de bezerro (calfskin)",
  "desc":"Bota da linha Combat Strike da Balenciaga, que reinterpreta o calcado utilitario com proporcoes marcantes e atitude urbana. Em couro na cor verde oliva, com bico extra arredondado, solado de borracha dentada robusto e acabamento worn-out (desgastado). Fabricada na Italia.",
  "imgs":[("c0be7c0d-bdd9-4a32-a9f3-f396346bb8e8","F"),("7d0c472d-3a41-475e-97bc-906c51e8fcce","I"),("1394624c-ab9e-4d3e-a7a7-4bdb7b45b83c","D"),("8a09f6f2-502a-43b9-82f8-44589e10eeb2","E"),("2f677ab0-a37f-43d0-bcad-777d61f0f783","A"),("86ad84c5-da8b-49f5-bf49-61e6b96f0975","G"),("02c5808c-72c6-409e-858f-c6e0de124e17","H")]},
 {"sku":"A006TTWCH717290","model":"Arctic Boot","cor_en":"Cognac Moka","cor_pt":"conhaque e moca","eur":1100,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Nubuck de bezerro com efeito desgastado e nappa de cordeiro",
  "desc":"Bota Arctic da Balenciaga em nubuck de bezerro com efeito worn-out (desgastado) na cor conhaque e nappa de cordeiro na cor moca. Modelo encorpado e robusto para o frio. Fabricada na Italia.",
  "imgs":[("13fc4708-3faf-4570-95d9-b13aa4b4fc02","F"),("669057ab-85c4-44c6-b836-6cbd94a9b699","J"),("38875cb6-1bbd-4969-9608-cfb3a7b46afd","I"),("ac333c5f-4110-49cb-af75-6d858b14c9ca","A"),("17fb3435-9f56-4faf-9d22-6729683301bb","G"),("9c771e30-e253-4deb-9196-5d3b7e0f8e49","H")]},
 {"sku":"A002WNW17W11081","model":"Combat Strike Boot","cor_en":"Denim Blue","cor_pt":"azul denim","eur":1190,
  "eu":[41,42,43,44,45],"mat":"Couro de bezerro (calfskin) com efeito denim",
  "desc":"Bota da linha Combat Strike da Balenciaga, que reinterpreta o calcado utilitario com proporcoes marcantes e atitude urbana. Em couro com efeito denim na cor azul, com bico extra arredondado, solado de borracha dentada robusto e acabamento worn-out (desgastado). Fabricada na Italia.",
  "imgs":[("63921093-e96f-4d8c-8bf7-9400fcb5606a","F"),("132d6097-452e-429e-adcf-57d3ebf896a7","J"),("e40e58ed-7118-4c0f-a12c-cfee48d668d3","D"),("c86a2577-92a9-4edc-b56c-555dd4f0a80e","E"),("2ca9bef6-86e7-4004-83b2-85823991e564","A"),("45f962d7-6569-409b-8f8f-6bfee3045368","G"),("2825111f-33d3-4c48-b6fc-ac7c5cda38b1","H")]},
 {"sku":"873433WCB432981","model":"Venom Mini Bootie","cor_en":"Light Espresso","cor_pt":"espresso claro","eur":1290,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Couro",
  "desc":"Minibotim da colecao Venom da Balenciaga, que recontextualiza calcados classicos com atitude robusta enraizada na cultura do automobilismo (motorsport). Em couro na cor espresso claro, de cano curto. Fabricado na Italia.",
  "imgs":[("78677aa8-fa43-4544-b5ab-46445196bae0","F"),("c830152f-bb60-41a3-bc31-1088f55a45c8","J"),("cf94a94f-14cf-4eb9-889f-82a7040b8f26","I"),("67123808-61b9-4fa4-a9e6-b4ad13e2425d","D"),("def31f2e-d92c-4fdb-a8be-ef4c94393685","G"),("6ef6b81e-7fc0-4e82-b63f-e793a3707f64","H")]},
]

def main():
    out = []
    for p in P:
        eu = [s for s in p["eu"] if 35 <= s <= 47]
        br = [str(s - 2) for s in eu]
        nota = f"Numeracao brasileira {', '.join(br)} (equivale ao europeu {', '.join(str(s) for s in eu)})"
        nome = f"BALENCIAGA {p['model']} {p['cor_en']}".upper()
        preco = preco7(p["eur"])
        bullets = [f"Material: {p['mat']}", f"Modelo: {p['model']}", nota,
                   "Fabricada na Italia", "Peca original Balenciaga, importada \u00b7 pronta entrega"]
        seo_t = f"Bota Balenciaga {p['model']} {p['cor_en']} Original"[:70]
        seo_d = (f"Bota Balenciaga {p['model']} na cor {p['cor_pt']}, couro original importado. "
                 f"Numeracao BR, em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
        tags = ["balenciaga", "botas", p["model"].lower(), p["cor_en"].lower()]
        out.append({
            "name": nome, "brand": "Balenciaga", "marca_header": "BALENCIAGA",
            "secao": "CAIMENTO & MATERIAL", "images": imgs(p["sku"], p["imgs"]), "color": p["cor_en"],
            "price_brl": float(preco), "descricao": p["desc"], "caimento_material": bullets,
            "seo_title": seo_t, "seo_description": seo_d, "tags": tags,
            "sizes": br, "category_id": CAT, "weight": 1.3, "stock": 1,
        })
    from collections import Counter
    dups = [n for n, c in Counter(x["name"] for x in out).items() if c > 1]
    json.dump(out, open("/home/claude/nuvemshop-stock-sync/balenciaga_botas.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("gerados:", len(out), "| duplicados:", dups)
    for x in out:
        print(x["name"], "| R$", int(x["price_brl"]), "| BR", x["sizes"], "|", len(x["images"]), "fotos")

main()
