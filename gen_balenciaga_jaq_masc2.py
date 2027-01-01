# -*- coding: utf-8 -*-
"""Jaquetas masculinas Balenciaga (2a leva) -> balenciaga_jaquetas_masculino2.json (cat 37385986).
EUR*6.5+5900 (termina em 7). Letras BR; numeracao italiana masc (44-56) -> letras (44=PP..56=3GG).
Titulo EN, desc PT 3a pessoa, todas as fotos."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=37385986; ADD=5900
DAM="https://balenciaga.dam.kering.com/asset/{u}/eCom/{s}_{v}.jpg"
LET={"XXXS":"3PP","XXS":"2PP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","XXL":"2GG","XXXL":"3GG"}
ITJ={"42":"2PP","44":"PP","46":"P","48":"M","50":"G","52":"GG","54":"2GG","56":"3GG","58":"4GG"}
def preco7(e):
    b=Decimal(str(e))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
def conv(sizes):
    if all(s.isdigit() for s in sizes):
        br=[ITJ.get(s,s) for s in sizes]
        return br, f"Numeracao em letras {', '.join(br)} (equivale ao tamanho italiano {', '.join(sizes)})"
    else:
        br=[LET.get(s,s) for s in sizes]
        return br, f"Numeracao em letras {', '.join(br)} (equivale ao padrao europeu {', '.join(sizes)})"
P=[
 {"m":"Hooded Hybrid Leather Blouson","c":"Black","cp":"preto","eur":3800,"sz":["S","M","L","XL"],"mat":"Couro bullskin",
  "d":"Jaqueta (blouson) hibrida com capuz da Balenciaga, em couro bullskin macio e brilhante na cor preto (look 96 da colecao Primavera 27).",
  "sku":"A00F00TQS041000","pr":[("F","72c26fd5-7bb1-4cb0-b227-0ac29de29958"),("G","1d2c970a-7ea0-4285-a585-4c9f1290983a"),("I","de77a577-279b-4fe3-b610-221e9f0911ed"),("H","153297d3-b6a5-4fd1-a2ee-96aefebd0087"),("J","08726e4f-8c19-4891-98ac-74df7564fae0"),("L","497c3762-f718-4d85-9230-ad3316d3490b")]},
 {"m":"Hybrid Jersey Outerwear","c":"Khaki","cp":"caqui","eur":1200,"sz":["XXS","XS","S","M","L","XL","XXL"],"mat":"Moletom heavy fleece",
  "d":"Peca de outerwear hibrida da Balenciaga, em moletom pesado (heavy fleece) na cor caqui.",
  "sku":"A00GC1TUVA52840","pr":[("F","a7ec8e09-41c5-478d-9520-952eca150666"),("G","7da2e0ce-a596-47e6-8bc4-e2d29c6cec5a"),("I","0bafbedd-0d21-4e8d-ac13-1138509a35ec"),("H","c1e5b8ca-9f09-422a-a978-d5b9529176a6"),("J","ba4db91e-475d-4b8f-b14e-311e36d3672c"),("L","7e5844af-55df-4b9c-bea0-042b293275b2")]},
 {"m":"Hooded Bomber","c":"Black","cp":"preto","eur":2400,"sz":["44","46","48","50","52","54","56"],"mat":"Sarja de algodao",
  "d":"Jaqueta bomber com capuz da Balenciaga, em sarja de algodao na cor preto.",
  "sku":"A00AXDTUP271000","pr":[("F","4442b75c-83a0-4198-9545-b35bdc369fca"),("G","1a1d21be-fddf-4e0a-9ddc-f3918e629219"),("I","aafba73c-d9e1-4387-a855-70c51eafac5e"),("H","00aaab9d-3cdf-42d5-a2af-08f105702e20"),("J","b42ae913-3ecd-4a48-88f8-c6299b9c496c"),("L","409b4a90-3769-4489-af18-a8debd451720")]},
 {"m":"Hooded Bomber Technical","c":"Black","cp":"preto","eur":2800,"sz":["44","46","48","50"],"mat":"Poliamida tecnica e jersey de algodao",
  "d":"Jaqueta bomber com capuz da Balenciaga, em poliamida tecnica e jersey de algodao na cor preto.",
  "sku":"866531TQM111000","pr":[("F","2a5e9e19-fcc6-4430-ac41-550b31f842e7"),("G","5a72f2b6-a8db-42e4-aaf8-c310bbf9deaf"),("J","9f68e433-c619-40dd-88f9-ece123db7478"),("L","77e77f87-92d0-42fc-9406-1cc2fc05de7c")]},
 {"m":"Double Breasted Trench Coat","c":"Beige","cp":"bege","eur":2600,"sz":["44","46","48","50","52","54","56"],"mat":"Tafeta ultraleve",
  "d":"Trench coat trespassado (double-breasted) da Balenciaga, em tafeta ultraleve na cor bege (looks 19 e 21 da colecao Primavera 27).",
  "sku":"A00GKMTVO359501","pr":[("F","31e4ad02-bd36-44ba-91ac-aff9a53309eb"),("G","44e20dc7-1df2-41b8-bb47-84969825409e"),("I","e21d8beb-4a03-4f60-b13c-65074bf428e3"),("H","85f2bc0b-261c-4505-8799-741156c1e4a6"),("J","34e311ed-ffda-43cc-aff8-920ca047dc03"),("L","6a5d2079-df4d-445e-9a32-43191f598f51")]},
 {"m":"Gathered Trench Coat","c":"Anis","cp":"anis (verde-anis)","eur":2600,"sz":["44","46","48","50","52","54","56"],"mat":"Tafeta ultraleve",
  "d":"Trench coat franzido da Balenciaga, em tafeta ultraleve na cor anis (verde-anis) (looks 19 e 21 da colecao Primavera 27).",
  "sku":"A00GKLTVO353236","pr":[("F","190dbea6-a60b-4638-a849-f4d39447a9d6"),("G","6d6b1baa-168d-4b48-b707-bfbf162112c9"),("I","0b0d0696-65ba-476c-a8b5-07281321e1c6"),("H","95cd33d9-164a-4a8a-9e6b-07e91861c9e2"),("J","93eb52c5-f30b-4fa8-96ab-499a54317fc0"),("L","b8e8d88a-fc6f-4190-822f-8b8495d22ef1")]},
 {"m":"Double Front Trench Coat","c":"Light Beige","cp":"bege claro","eur":6900,"sz":["44","46","48","50","52","54","56"],"mat":"Sarja de algodao",
  "d":"Trench coat de dupla frente da Balenciaga, em sarja de algodao na cor bege claro (look 77 da colecao Primavera 27).",
  "sku":"A00GM5TUP279710","pr":[("F","b8d97f7b-c24d-4c85-9a4b-6ec2153844e0"),("G","4729baa5-abc3-4855-8854-c5ddc052700f"),("I","223b80ae-1a66-4670-b12d-a81d189b3116"),("H","b03761b1-0230-40db-adc3-67d0c9631410"),("J","8286572e-7c9c-41a2-9a65-b3efd2d21ccd"),("L","70bbd110-8f30-4c68-a156-19c5ee86fcca")]},
 {"m":"Embroidered Jacket","c":"Grey","cp":"cinza","eur":8000,"sz":["S","M","L"],"mat":"Poliester com flores bordadas em 3D",
  "d":"Jaqueta bordada da Balenciaga, em poliester na cor cinza, com flores bordadas em 3D (look 42 da colecao Primavera 27).",
  "sku":"A00IX2TVRB71240","pr":[("F","e7b37467-d4f5-44cc-becb-e9b6f1479dbc"),("G","68ec4f5b-cd57-4b44-8d9f-89e1692d3453"),("I","3ad80dc0-a794-4a7e-a7d9-ba728d11a6bc"),("H","e1afd89d-2775-4057-a58f-74fc5fcd9a4e"),("J","33be747f-8090-4b13-8431-a77013a41a3a"),("L","83a28462-abf5-48c9-be5c-376935bf9fa2")]},
 {"m":"Bodies Cutline Tracktop","c":"Black Grey Blue","cp":"preto, cinza e azul","eur":1400,"sz":["XXS","XS","S","M","L","XL","XXL"],"mat":"Poliamida e elastano",
  "d":"Jaqueta esportiva (tracktop) Bodies Cutline da Balenciaga, em poliamida e elastano nas cores preto, cinza e azul (look 51 da colecao Primavera 27).",
  "sku":"A00GZPTVVT51271","pr":[("F","285d9234-5889-4962-8312-8b0253294aa6"),("G","c9eb9826-1172-456b-85d8-766f2e11bd03"),("I","8e9856f6-dbd3-42ba-9651-53166b648b6f"),("H","2bfe7706-7e01-437f-8e19-8861247f0d3c"),("J","6fe01513-d4cb-472e-9627-d3639c2cf5a7"),("L","4f8ef482-85f8-4298-b3b0-84107895f7b6")]},
 {"m":"Bodies Hybrid Windbreaker Jacket","c":"Dark Navy","cp":"azul-marinho escuro","eur":3300,"sz":["44","46","48","50","52","54","56"],"mat":"La barathea",
  "d":"Jaqueta corta-vento hibrida Bodies da Balenciaga, em la barathea na cor azul-marinho escuro (look 49 da colecao Primavera 27).",
  "sku":"A00GKYTTT124100","pr":[("F","4323b642-2e85-404c-867a-288398d41d7c"),("D","e41f141a-1ee9-4508-9cff-eca626ae6346")]},
 {"m":"Puffer Jacket","c":"Dark Navy","cp":"azul-marinho escuro","eur":2800,"sz":["44","46","48","50","52","54","56"],"mat":"Nylon leve e fosco",
  "d":"Jaqueta puffer da Balenciaga, em nylon leve e fosco na cor azul-marinho escuro.",
  "sku":"A00G1WTPO394100","pr":[("F","264532ea-ed22-4a3e-bcc7-8a863da6a6b8"),("G","8ce27b58-27a7-4e97-8cf8-d1f35138fe3d"),("I","6aa3206a-7acb-4935-b3d2-fb7bb354f7df"),("H","6cc076ff-86ae-4416-985d-22059a19f9e3"),("J","5ec80f70-6cc7-46af-a990-625deb7213f3"),("L","fbf49144-be2b-4aac-b287-55576ebddbef")]},
 {"m":"Damien Hirst Icons Bomber","c":"Khaki","cp":"caqui","eur":4200,"sz":["44","46","48","50","52","54","56"],"mat":"Textil",
  "d":"Jaqueta bomber Icons da colaboracao Balenciaga x Damien Hirst, na cor caqui, em celebracao aos 25 anos da iconica bolsa Le City da Balenciaga.",
  "sku":"A00GNLTWO012840","pr":[("F","656dba9d-298e-4aa7-aeb8-8b11f99b8fd6"),("D","82431f72-5565-4e70-b907-8ea6ab2e3a99"),("G","0a7f5efa-f549-45df-8a05-ed59f69df77c"),("J","2abd1584-7db6-4ebc-a8b4-814629162cf5")]},
 {"m":"Damien Hirst Icons Boxy Fit Jacket","c":"Blue","cp":"azul","eur":3200,"sz":["XXS","XS","S","M","L","XL"],"mat":"Textil",
  "d":"Jaqueta Icons de ajuste boxy da colaboracao Balenciaga x Damien Hirst, na cor azul, em celebracao aos 25 anos da iconica bolsa Le City da Balenciaga.",
  "sku":"A00K97TUW584129","pr":[("F","8831fbaf-0ed6-4b75-aa86-a703a29fa917"),("D","980004a9-eebe-43bf-804f-f21f2ea1a93a"),("G","ce27c755-6ed6-4d25-b232-306eaf364eac"),("J","44e9bf50-c801-45ae-8d15-21e00e372ffd"),("L","a5f4e626-89f6-4f9b-85e5-27f1c7e0da30")]},
 {"m":"Cocoon Bomber","c":"Black","cp":"preto","eur":2300,"sz":["44","46","48","50","52","54","56"],"mat":"Sarja",
  "d":"Jaqueta bomber cocoon da Balenciaga, em sarja na cor preto.",
  "sku":"A009J9TUO211000","pr":[("F","fb323f92-d26a-48d6-b67e-46784740be88"),("G","c2dc73dd-45f3-481a-827c-41f0a39b4510"),("I","2fbbe129-b153-46b5-abc0-a08ade599ff4"),("H","82afaa2d-7092-476c-8aba-325606ca8a10"),("J","99c4efd6-2a92-478f-9797-54811ca4f327")]},
 {"m":"Blouson","c":"Khaki","cp":"caqui","eur":4200,"sz":["XXS","XS","S","M","L","XL","XXL"],"mat":"Couro de cordeiro camurca (suede)",
  "d":"Jaqueta (blouson) da Balenciaga, em couro de cordeiro camurca (suede) macio na cor caqui.",
  "sku":"850014TVS152443","pr":[("F","b123243e-aa89-4931-ad8f-77b83576d653"),("G","031905ea-9148-473b-9135-bed80f230ac5"),("I","f15c64d9-aee5-40b7-b9b9-5ac73e7488a7"),("H","cab4bc7b-48c1-48ca-ac96-76be8c927d74"),("J","1c1229a6-534f-4c04-bf8a-7f4a1ecfc80b"),("L","741db4f5-7a59-49ee-aec4-ab5798c7ec91")]},
 {"m":"Short Peacoat","c":"Black","cp":"preto","eur":3300,"sz":["44","46","48","50","52","54","56"],"mat":"La texturizada",
  "d":"Casaco marinheiro curto (peacoat) da Balenciaga, em la texturizada na cor preto.",
  "sku":"A001XMTUU161000","pr":[("F","b7b1292f-bcdc-4b46-a98b-aaac91fe5413"),("G","3e2c036a-4b1b-4e1d-9bd2-6bcca24d9149"),("I","9c33b585-f4df-4a01-bdc9-f29c6990f4e0"),("H","24b7d457-a636-47a7-868e-c11f6b05bcbb"),("J","ed4485f7-8d41-44d2-a8f0-24562f804049"),("L","e807dfb8-efa3-4341-a1cb-69ee8c046b33")]},
]
out=[]
for p in P:
    br,nota=conv(p["sz"])
    nome=f"BALENCIAGA {p['m']} {p['c']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", f"Modelo: {p['m']}", nota, "Peca original Balenciaga, importada \u00b7 pronta entrega"]
    seo_t=f"Jaqueta Balenciaga {p['m']} {p['c']}"[:70]
    seo_d=(f"Jaqueta masculina Balenciaga {p['m']} na cor {p['cp']}, original e importada. Em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Balenciaga","marca_header":"BALENCIAGA","secao":"CAIMENTO & MATERIAL",
      "images":[DAM.format(u=u,s=p["sku"],v=v) for (v,u) in p["pr"]],"color":p["c"],
      "price_brl":float(preco),"descricao":p["d"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["balenciaga","jaquetas","masculino",p["c"].lower()],
      "sizes":br,"category_id":CAT,"weight":1.2,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/balenciaga_jaquetas_masculino2.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
