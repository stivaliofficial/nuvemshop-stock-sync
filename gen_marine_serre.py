# -*- coding: utf-8 -*-
"""MARINE SERRE novidades (cat 42801353). 21 links -> 20 anuncios (bolsa Strike junta 2 cores).
Formula EUR*6.5+4877 final 7. Titulo MARCA+PECA maiusculo sem hifen. Desc PT 3a pessoa. Todas as fotos.
Calcado EU-2. Roupa letras->BR (XXS=XPP..XXXL=3GG); roupa numerica FR 34=PP,36=P,38=M,40=G,42=GG. So disponiveis."""
import json
from decimal import Decimal
CAT = 42801353
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
def preco(eur): return round7(float(Decimal(str(eur)) * Decimal("6.5") + Decimal(4877)))
def titulo(t): 
    return ("MARINE SERRE " + t).upper().replace("-", " ").replace("  ", " ").strip()
SHOE = {35:"33",36:"34",37:"35",38:"36",39:"37",40:"38",41:"39"}
LET = {"XXS":"XPP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","XXL":"2GG","XXXL":"3GG"}
FR = {"34":"PP","36":"P","38":"M","40":"G","42":"GG","44":"2GG"}
def cvt(av, kind):
    if kind=="shoe": return [SHOE[int(s)] for s in av]
    if kind=="let": return [LET[s] for s in av]
    if kind=="fr": return [FR[str(s)] for s in av]
    return ["\u00danico"]
out=[]
def add(code, titpeca, color, eur, kind, av, imgs, desc, bullets, seo_t, seo_d, weight):
    out.append({
        "name": titulo(titpeca), "brand": "Marine Serre", "marca_header": "MARINE SERRE", "secao": "DETALHES",
        "color": color, "price_brl": preco(eur),
        "images": imgs, "imagens_por_url": True,
        "descricao": desc, "caimento_material": bullets,
        "seo_title": seo_t[:70], "seo_description": seo_d[:160],
        "tags": ["marine serre", "importado"],
        "sizes": cvt(av, kind), "category_id": CAT, "weight": weight, "stock": 1,
    })

B="https://cdn.shopify.com/s/files/1/0563/8989/4284/files/"

# 1 sneakers TYKO II - 3 cores (Black, Gold, Silver), foto por cor, tamanhos EU-2 por cor
PT=preco(590)
out.append({
 "name": titulo("MS RISE TYKO II SNEAKERS"),"brand":"Marine Serre","marca_header":"MARINE SERRE","secao":"DETALHES",
 "color":"3 cores","price_brl":PT,"variant_attr":"Cor","variant_attr2":"Tamanho","single_attr":False,
 "color_variants":[
   {"cor":"Black","price_brl":PT,"img":B+"MSN003A_RLEA0080_BK99_P_1e0fcc22-b11e-4440-a8cd-72eb59760721.png","sizes":["34","35","36","37","38","39"]},
   {"cor":"Gold","price_brl":PT,"img":B+"WSN003A_CLEA0074_MT50_P_b1f23b7a-9808-44ac-a447-56f665b5ef7c.png","sizes":["33","34","35","36","37","38","39"]},
   {"cor":"Silver","price_brl":PT,"img":B+"WSN003A_CLEA0074_MT10_P.png","sizes":["33","34","35","36","37","38","39"]},
 ],
 "descricao":"Tenis MS Rise Tyko II da Marine Serre, com fechamento em cadarco e cabedal construido em mix de nylon, couro nappa e camurca. Forro 100% poliester e logo Marine Serre em relevo. Escolha a cor e o tamanho.",
 "caimento_material":["Cabedal em nylon, couro nappa e camurca","Fechamento em cadarco","Logo Marine Serre em relevo","Forro 100% poliester"],
 "seo_title":"Marine Serre MS Rise Tyko II Sneakers - Tenis"[:70],
 "seo_description":"Tenis Marine Serre MS Rise Tyko II em nylon, nappa e camurca, cores Black, Gold e Silver. Original, importado, ate 12x na Stivali."[:160],
 "tags":["marine serre","tenis","sneakers","importado"],"sizes":["33","34","35","36","37","38","39"],"category_id":CAT,"weight":1.1,"stock":1,
})
# 2 ballerina flats gold
add("wfl079","MOON EMBOSSED LEATHER BALLERINA FLATS","Gold",550,"shoe",[36,37,38,39,40,41],
 [B+"WFL002A_RLEA0079_MT50_P_80fd2a16-ead4-4fc0-9845-49a91efedbab.png",B+"WFL002A_RLEA0079_MT50_2_a82815dd-577a-4636-b6b0-b0a828d9c38d.png",B+"WFL002A_RLEA0079_MT50_3.png",B+"Goldballetflatsoutsolepairtransparent.png"],
 "Sapatilha (ballerina) da Marine Serre em couro com a estampa Moon em relevo, modelo slip-on. Forro 100% em pele de carneiro (sheepskin) e salto de 5 mm.",
 ["Couro com Moon em relevo","Modelo slip-on","Forro 100% sheepskin","Salto 5 mm"],
 "Marine Serre Moon Embossed Leather Ballerina Flats","Sapatilha Marine Serre em couro com Moon em relevo, slip-on, forro em pele de carneiro. Original, importado, ate 12x na Stivali.",0.8)
# 3 ms loaf
add("msloaf","METAL FREE LEATHER MS LOAF","Black",670,"shoe",[36,37,38,39,40],
 [B+"WFW046A_RLEA0018_BK99_1_1fba684c-1b73-46a5-8b44-aaaaa2e89642.png",B+"WFW046A_RLEA0018_BK99_2_c3ecb093-af7e-44ed-8ec0-945a756d957e.png",B+"WFW046A_RLEA0018_BK99_3_2110273c-9505-4ed3-945e-7ab88fc5af67.png",B+"WFW046A_RLEA0018_BK99_L_2.jpg",B+"WFW046A_RLEA0018_BK99_L.jpg"],
 "Mocassim (loafer) MS Loaf da Marine Serre em couro metal free, modelo slip-on, com forro 100% em couro de bezerro (calfskin) e logo MS em relevo.",
 ["Couro metal free","Modelo slip-on (loafer)","Forro 100% calfskin","Logo MS em relevo"],
 "Marine Serre Metal Free Leather MS Loaf - Loafer","Loafer Marine Serre MS Loaf em couro metal free, slip-on, logo MS em relevo. Original, importado, ate 12x na Stivali.",0.9)
# 4 kiss high boots
add("wbo002","SMOOTH LEATHER MS KISS HIGH BOOTS","Black",1300,"shoe",[36,38,39,40,41],
 [B+"WBO002A_CLEA0005_BK99_BLACK_4.png",B+"WBO001A_CLEA0005_BK99_BLACK_4_2_a2132e75-7593-4ef0-997e-bb873cfa1cd0.png",B+"WBO003A_CLEA0005_BK99_BLACK_5.png"],
 "Bota alta MS Kiss da Marine Serre em couro liso (smooth leather), com fechamento em ziper, forro 100% em pele de carneiro e logo MS em relevo.",
 ["Couro liso (smooth leather)","Cano alto com ziper","Forro 100% sheepskin","Logo MS em relevo"],
 "Marine Serre Smooth Leather MS Kiss High Boots","Bota alta Marine Serre MS Kiss em couro liso, ziper, forro em pele de carneiro. Original, importado, ate 12x na Stivali.",1.5)
# 5 printed canvas ballerina pink
add("wfl077","MOON PRINTED CANVAS BALLERINA FLATS","Flamingo Pink",550,"shoe",[35,36,37,38,39,41],
 [B+"WFL002A_RLEA0077_PK20_P_5d5dd6eb-bbbd-4db3-b9fb-2478a3d6cf72.png",B+"WFL002A_RLEA0077_PK20_2_7cd9bf6b-c861-42f9-9fb5-cfb4c64c184e.png",B+"WFL002A_RLEA0077_PK20_3_d2222c10-3eda-41f6-b818-3e1a68db5fa7.png",B+"WFL002A_RLEA0077_PK20_4.png"],
 "Sapatilha (ballerina) da Marine Serre em canvas com estampa Moon all over, modelo slip-on. Forro 100% em pele de carneiro e salto de 5 mm.",
 ["Canvas com estampa Moon all over","Modelo slip-on","Forro 100% sheepskin","Salto 5 mm"],
 "Marine Serre Moon Printed Canvas Ballerina Flats","Sapatilha Marine Serre em canvas com Moon all over, slip-on. Original, importado, ate 12x na Stivali.",0.8)
# 6 kitten heel mules
add("wcs002","MESH FLOCK KITTEN HEEL MULES","Black",690,"shoe",[35,36,37,38,39,40,41],
 [B+"WCS002A_RWOV0052_BK99_P_2.png",B+"WCS002A_RWOV0052_BK99_2.png",B+"WCS002A_RWOV0052_BK99_233_2.png",B+"WCS002A_RWOV0052_BLACK_4.png",B+"WCS002A_RWOV0052_BK99_L.jpg"],
 "Mule de salto kitten da Marine Serre em mesh flock, modelo slip-on, com rebite Moon assinatura na frente. Forro 100% em pele de carneiro e salto de 50 mm.",
 ["Mesh flock com rebite Moon na frente","Modelo mule slip-on","Forro 100% sheepskin","Salto kitten 50 mm"],
 "Marine Serre Mesh Flock Kitten Heel Mules","Mule kitten Marine Serre em mesh flock com rebite Moon, salto 50mm. Original, importado, ate 12x na Stivali.",0.8)

# 7+19 bag STRIKE (2 cores)
PB=preco(750)
out.append({
 "name": titulo("MOON LEATHER STRIKE"), "brand":"Marine Serre","marca_header":"MARINE SERRE","secao":"DETALHES",
 "color":"2 cores","price_brl":PB,"variant_attr":"Cor","single_attr":True,
 "color_variants":[{"cor":"Gold","price_brl":PB,"img":B+"WBA019A_RLEA0079_MT50_P.png"},{"cor":"Flamingo Pink","price_brl":PB,"img":B+"WBA019A_RLEA0077_PK20_P_2.png"}],
 "descricao":"Bolsa Moon Strike da Marine Serre em couro, com logo Moon em relevo e forro jacquard Moon assinatura (100% poliester). Disponivel em duas cores. Escolha a cor.",
 "caimento_material":["Couro com logo Moon em relevo","Forro jacquard Moon assinatura (100% poliester)","Tamanho unico"],
 "seo_title":"Marine Serre Moon Leather Strike - Bolsa"[:70],
 "seo_description":"Bolsa Marine Serre Moon Strike em couro, logo Moon em relevo, cores Gold e Flamingo Pink. Original, importado, ate 12x na Stivali."[:160],
 "tags":["marine serre","bolsa","importado"],"sizes":["\u00danico"],"category_id":CAT,"weight":0.8,"stock":1,
})

# 8 long dress
add("wdr525","PLUMETIS MOON MESH AND SHINY JERSEY LONG DRESS","Black",990,"let",["XS","S","M","L","XXL"],
 [B+"WDR525A_CJER0107_BK99_P.png",B+"WDR525A_CJER0107_BK99_1.png",B+"WDR525A_CJER0107_BK99_4.png",B+"WDR525A_CJER0107_BK99_3.png",B+"WDR525A_CJER0107_BK99_5.png",B+"WDR525A_CJER0107_BK99_2.png"],
 "Vestido longo da Marine Serre em mesh plumetis e jersey acetinado, com gola alta (highneck) e Moonogram flocado.",
 ["Mesh plumetis + jersey acetinado","Gola alta (highneck)","Moonogram flocado"],
 "Marine Serre Plumetis Moon Mesh Shiny Jersey Long Dress","Vestido longo Marine Serre em mesh plumetis e jersey acetinado, gola alta, Moonogram. Original, importado, ate 12x na Stivali.",0.7)
# 9 bodysuit top
add("wto528","PLUMETIS MOON MESH & SHINY JERSEY LONG SLEEVES BODYSUIT TOP","Black",590,"let",["XS","S","M","L","XL"],
 [B+"WTO528A_CJER0107_BK99_P.png",B+"WTO528A_CJER0107_BK99_1.png",B+"WTO528A_CJER0107_BK99_2.png",B+"WTO528A_CJER0107_BK99_4.png",B+"WTO528A_CJER0107_BK99_5.png",B+"WTO528A_CJER0107_BK99_6.png"],
 "Body (bodysuit) de manga longa da Marine Serre em mesh plumetis e jersey acetinado, com gola alta e Moonogram flocado.",
 ["Mesh plumetis + jersey acetinado","Body de manga longa, gola alta","Moonogram flocado"],
 "Marine Serre Plumetis Moon Mesh Jersey Bodysuit Top","Body Marine Serre manga longa em mesh plumetis e jersey, gola alta, Moonogram. Original, importado, ate 12x na Stivali.",0.4)
# 10 legging
add("wpa197","PLUMETIS MOON MESH LEGGING","Black",390,"let",["XS","S","M","L","XL","XXL"],
 [B+"WPA197A_CJER0107_BK99_P.png"],
 "Legging da Marine Serre em mesh plumetis com Moonogram flocado e cos elastico.",
 ["Mesh plumetis com Moonogram flocado","Cos elastico"],
 "Marine Serre Plumetis Moon Mesh Legging","Legging Marine Serre em mesh plumetis com Moonogram flocado e cos elastico. Original, importado, ate 12x na Stivali.",0.4)
# 11 baby fit tee
add("wtt012","MOON LOGO VELVET FLEECE SHORT SLEEVES BABY FIT T-SHIRT","Black",220,"let",["XS","S","M","L","XL","XXL"],
 [B+"WTT012A_RJER0030_BK99_P.png",B+"WTT012A_RJER0030_BK99_2_2.png",B+"WTT012A_RJER0030_BK99_1.png",B+"WTT012A_RJER0030_BK99_3_2.png",B+"WTT012A_RJER0030_BK99_4_2.png"],
 "Camiseta baby fit de manga curta da Marine Serre em velvet fleece, com gola redonda e pingente (charm) Moon.",
 ["Velvet fleece","Gola redonda, modelagem baby fit","Pingente (charm) Moon"],
 "Marine Serre Moon Logo Velvet Fleece Baby Fit T Shirt","Camiseta baby fit Marine Serre em velvet fleece com charm Moon. Original, importado, ate 12x na Stivali.",0.3)
# 12 highneck top brown/black
add("wto388","MOONOGRAM MESH FLOCK LONG SLEEVE HIGHNECK TOP","Brown / Black",290,"let",["XXS","XS","S","M","L","XL","XXL"],
 [B+"WTO388A_CJER0005_BR32_P_1.png",B+"WTO388A_CJER0005_BR32_1.png",B+"WTO388A_CJER0005_BR32_2.png",B+"WTO388A_CJER0005_BR32_3.png",B+"WTO388A_CJER0005_BR32_4.png",B+"WTO388A_CJER0005_BR32_5.png"],
 "Top de gola alta e manga longa da Marine Serre em mesh com Moonogram flocado. Mangas extralongas com furo para o polegar, gola reforcada e etiqueta da marca na costura lateral.",
 ["Mesh com Moonogram flocado","Mangas extralongas com furo para o polegar","Gola alta reforcada","Etiqueta da marca na costura lateral"],
 "Marine Serre Moonogram Mesh Flock Highneck Top","Top Marine Serre gola alta manga longa em mesh Moonogram, furo para polegar. Original, importado, ate 12x na Stivali.",0.4)
# 13 crewneck top
add("wts006","MESH EMBROIDERY PRINTED JERSEY LONG SLEEVES CREWNECK TOP","Black",380,"let",["XXS","XS","S","M","L","XL","XXL","XXXL"],
 [B+"WTS006_CJER0124_BK99_P.png",B+"WTS006C_CJER0124_BK99_1.png",B+"WTS006C_CJER0124_BK99_2.png",B+"WTS006C_CJER0124_BK99_3.png",B+"WTS006C_CJER0124_BK99_4.png"],
 "Top de manga longa da Marine Serre em jersey com bordado em mesh e estampa posicionada, gola redonda e barra elastica.",
 ["Jersey com bordado em mesh","Estampa posicionada (placement print)","Gola redonda","Barra elastica"],
 "Marine Serre Mesh Embroidery Printed Jersey Crewneck Top","Top Marine Serre manga longa em jersey com bordado mesh e estampa posicionada. Original, importado, ate 12x na Stivali.",0.4)
# 14 double breasted jacket
add("uja089","TAILORING DOUBLE BREASTED JACKET","Black",1800,"let",["XS","S","M","L"],
 [B+"UJA089A_RWOV0067_BK99_P_2.png",B+"UJA089A_RWOV0067_BK99_1.png",B+"UJA089A_RWOV0067_BK99_2.png",B+"UJA089A_RWOV0067_BK99_3_1.png",B+"UJA089A_RWOV0067_BK99_2_3.png",B+"UJA089A_RWOV0067_BK99_4_1.png",B+"UJA089A_RWOV0067_BK99_5.png",B+"UJA089A_RWOV0067_BK99_6.png",B+"UJA089A_RWOV0067_BK99_7.png",B+"UJA089A_RWOV0067_BK99_8.png",B+"UJA089A_RWOV0067_BK99_9.png"],
 "Blazer trespassado (double breasted) de alfaiataria da Marine Serre, com botoes Moon, bolsos com lapela e ombreiras. Acompanha plastrom de camisa destacavel (botoes de madreperola gravados) e forro jacquard Moon.",
 ["Alfaiataria trespassada com botoes Moon","Plastrom de camisa destacavel (botoes de madreperola)","Bolsos com lapela + ombreiras","Forro jacquard Moon"],
 "Marine Serre Tailoring Double Breasted Jacket","Blazer trespassado Marine Serre de alfaiataria, botoes Moon, plastrom destacavel. Original, importado, ate 12x na Stivali.",1.2)
# 15 jacquard dress beige
add("wdr488","MIX FABRICS JACQUARD DRESS","Beige",1500,"let",["S","M"],
 [B+"WDR488A_RWOV0063_BG20_P.png",B+"WDR488A_RWOV0063_BG20_1.png",B+"WDR488A_RWOV0063_BG20_4.png",B+"WDR488A_RWOV0063_BG20_3.png",B+"WDR488A_RWOV0063_BG20_2.png",B+"WDR488A_RWOV0063_BG20_5.png"],
 "Vestido da Marine Serre em mix de tecidos jacquard, com gola redonda, ziper invisivel nas costas e patch bordado com o logo Moon.",
 ["Mix de tecidos jacquard","Gola redonda","Ziper invisivel nas costas","Patch bordado logo Moon"],
 "Marine Serre Mix Fabrics Jacquard Dress","Vestido Marine Serre em mix de tecidos jacquard, patch bordado Moon. Original, importado, ate 12x na Stivali.",0.7)
# 16 quilted cropped jacket
add("uja075","MOON QUILTED NYLON CROPPED JACKET","Black",1500,"let",["XS","S","M","L","XL"],
 [B+"UJA075A_CWOV0082_BK99_P.png",B+"UJA075A_CWOV0082_BK99_1_1170.png",B+"UJA075A_CWOV0082_BK99_2_1181.png",B+"UJA075A_CWOV0082_BK99_4_1186.png"],
 "Jaqueta cropped da Marine Serre em nylon matelasse (quilted) com padrao Moon. Gola de pelo, ziper com puxador Moon assinatura, dois bolsos chapados e forro completo com bolsos internos.",
 ["Nylon matelasse (quilted) Moon","Gola de pelo + ziper com puxador Moon","Dois bolsos chapados","Forro completo + patch de couro Marine Serre"],
 "Marine Serre Moon Quilted Nylon Cropped Jacket","Jaqueta cropped Marine Serre em nylon matelasse Moon, gola de pelo, puxador Moon. Original, importado, ate 12x na Stivali.",1.2)
# 17 bombers
add("wja083","BOMBERS","Black",1300,"fr",["34","36","38","40"],
 [B+"WJA083A_DWOV0111_BK99_BLACK_P.png",B+"WJA083A_DWOV0111_BK99_1.png",B+"WJA083A_DWOV0111_BK99_2.png",B+"WJA083A_DWOV0111_BK99_3.png",B+"WJA083A_DWOV0111_BK99_4.png",B+"WJA083A_DWOV0111_BK99_5.png"],
 "Jaqueta bomber da Marine Serre com ziper, bolsos frontais embutidos, franzido nas costas dos ombros, barra e punhos elasticos e forro jacquard Moon.",
 ["Fechamento em ziper","Bolsos frontais embutidos (welt)","Barra e punhos elasticos","Forro jacquard Moon + patch de couro Marine Serre"],
 "Marine Serre Bombers - Jaqueta Bomber","Jaqueta bomber Marine Serre com forro jacquard Moon, barra e punhos elasticos. Original, importado, ate 12x na Stivali.",1.1)
# 18 trench
add("uco042","BI-FABRICS TRENCH","Black",2500,"let",["XS","S","L"],
 [B+"UCO042A_DWOV0111_BK99_P.webp",B+"UCO042A_DWOV0111_BK99_6.png",B+"UCO042A_DWOV0111_BK99_7.png",B+"UCO042A_DWOV0111_BK99_8.png",B+"UCO042A_DWOV0111_BK99_9.png",B+"UCO042A_DWOV0111_BK99_10.png",B+"UCO042A_DWOV0111_BK99_1.png",B+"UCO042A_DWOV0111_BK99_2.png",B+"UCO042A_DWOV0111_BK99_3.png",B+"UCO042A_DWOV0111_BK99_4.png",B+"UCO042A_DWOV0111_BK99_5.png"],
 "Trench coat da Marine Serre em mix de tecidos (bi-fabrics), com gola dupla, botoes de chifre gravados, bolsos frontais embutidos e ombros raglan com tabs. Barra com pelo sintetico, cinto com fivela e forro jacquard Moon.",
 ["Mix de tecidos (bi-fabrics)","Gola dupla + botoes de chifre gravados","Barra com pelo sintetico + cinto com fivela","Forro jacquard Moon + patch de couro Marine Serre"],
 "Marine Serre Bi Fabrics Trench - Trench Coat","Trench coat Marine Serre em mix de tecidos, gola dupla, cinto com fivela, forro Moon. Original, importado, ate 12x na Stivali.",2.0)
# 20 tailoring long dress
add("wdr501","TAILORING LONG DRESS","Black",1300,"fr",["34","36","38"],
 [B+"WDR501A_RWOV0067_BK99_BLACK_P.png",B+"WDR501A_RWOV0067_BK99_1.png",B+"WDR501A_RWOV0067_BK99_2.png",B+"WDR501A_RWOV0067_BK99_3.png",B+"WDR501A_RWOV0067_BK99_4.png",B+"WDR501A_RWOV0067_BK99_5.png",B+"WDR501A_RWOV0067_BK99_6.png",B+"WDR501A_RWOV0067_BK99_3_0962_f4383135-9e13-4396-90c7-d85ee1dfba5b.png"],
 "Vestido longo de alfaiataria da Marine Serre com gola de pelo sintetico destacavel, ziper invisivel lateral e acabamento em pelo sintetico nos punhos e na barra.",
 ["Alfaiataria","Gola de pelo sintetico destacavel","Ziper invisivel lateral","Punhos e barra com pelo sintetico"],
 "Marine Serre Tailoring Long Dress - Vestido Longo","Vestido longo de alfaiataria Marine Serre, gola de pelo destacavel, ziper lateral. Original, importado, ate 12x na Stivali.",1.0)
# 21 biker jacket
add("wja082","MOON EMBOSSED LEATHER BIKER JACKET","Black",2900,"fr",["34","36","38","40","42"],
 [B+"WJA082A_RLEA0076_BK99_P.png",B+"WJA082A_RLEA0076_BK99_2.png",B+"WJA082A_RLEA0076_BK99_3.png",B+"WJA082A_RLEA0076_BK99_4.png",B+"WJA082A_RLEA0076_BK99_5.png"],
 "Jaqueta biker da Marine Serre em couro com estampa Moon em relevo. Gola com botoes de pressao gravados, ziper, mangas raglan, cinto integrado com fivela e forro jacquard Moon.",
 ["Couro com Moon em relevo","Gola com snaps gravados + ziper","Mangas raglan + cinto integrado com fivela","Forro jacquard Moon + patch de couro Marine Serre"],
 "Marine Serre Moon Embossed Leather Biker Jacket","Jaqueta biker Marine Serre em couro com Moon em relevo, mangas raglan, cinto com fivela. Original, importado, ate 12x na Stivali.",2.0)

json.dump(out, open("/home/claude/nuvemshop-stock-sync/marine_serre.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out),"anuncios | cat",CAT)
for p in out:
    nc = (str(len(p["color_variants"]))+" cores") if p.get("color_variants") else (str(len(p["images"]))+" fotos")
    print("  R$",int(p["price_brl"]),"|",p["color"],"|",nc,"| tam:","/".join(p["sizes"]),"|",p["name"])
