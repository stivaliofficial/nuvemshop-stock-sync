# -*- coding: utf-8 -*-
"""TWOJEYS -> twojeys.json (cat 37387927). Preco fixo R$2100 em todas as pecas.
5 pares (2 cores no mesmo anuncio, foto por cor) + 28 pecas unicas. Titulos em ingles."""
import json
CAT = 37387927
PRECO = 2100.0
B = "https://cdn.shopify.com/s/files/1/0065/6398/7554/files/"
TAGS = ["twojeys", "streetwear", "joias", "acessorios"]
out = []

def par(name, sizes, colorA, imgA, colorB, imgB, descricao, bullets, weight=0.4, s2="Tamanho"):
    out.append({
        "name": name, "brand": "TwoJeys", "marca_header": "TWOJEYS", "secao": "DETALHES",
        "color": "2 cores", "price_brl": PRECO,
        "variant_attr": "Cor", "variant_attr2": s2, "single_attr": False,
        "color_variants": [
            {"cor": colorA, "price_brl": PRECO, "img": B + imgA, "sizes": sizes},
            {"cor": colorB, "price_brl": PRECO, "img": B + imgB, "sizes": sizes}],
        "descricao": descricao, "caimento_material": bullets,
        "seo_title": (name.title() + " - TwoJeys")[:70],
        "seo_description": (descricao[:130] + " Original na Stivali.")[:160],
        "tags": TAGS, "sizes": sizes, "category_id": CAT, "weight": weight, "stock": 2})

def unico(name, color, imgs, sizes, descricao, bullets, weight=0.3):
    out.append({
        "name": name, "brand": "TwoJeys", "marca_header": "TWOJEYS", "secao": "DETALHES",
        "color": color, "price_brl": PRECO, "sizes": sizes,
        "images": [B + i for i in imgs], "imagens_por_url": True,
        "descricao": descricao, "caimento_material": bullets,
        "seo_title": (name.title() + " - TwoJeys")[:70],
        "seo_description": (descricao[:130] + " Original na Stivali.")[:160],
        "tags": TAGS, "category_id": CAT, "weight": weight, "stock": 2})

SELO = "Produto 100% original TwoJeys"
XS_XL = ["XS", "S", "M", "L", "XL"]
RING = ["10", "12", "14", "16", "18", "20", "22", "24"]
CM = ["18 cm", "21 cm"]
U = ["\u00danico"]

# ===== 5 PARES =====
par("TWOJEYS ICON FLANNEL SHIRT", XS_XL, "Cream", "flannelcream.jpg", "Pink", "FT009_e45cf108-1d1d-4fde-b589-78e5383ecb33.jpg",
    "Camisa de franela da TwoJeys com corte relaxado e toque macio, fechamento com botoes e caimento confortavel para o dia a dia. Disponivel em duas cores.",
    ["Camisa de franela, corte relaxado", "Toque macio e quentinho", "2 cores: Cream e Pink", SELO])
par("TWOJEYS ICON KNIT CREWNECK SWEATER", XS_XL, "Anthracite", "FT003_a27cd70e-c368-4023-93c1-78d148b96ffd.jpg", "Blue", "FT001_9cbdd7b0-6485-4b94-aee5-caabfd6d4274.jpg",
    "Sueter de trico da TwoJeys com gola redonda e malha encorpada, peca versatil e aconchegante para compor o look. Disponivel em duas cores.",
    ["Sueter de trico, gola redonda", "Malha encorpada e aconchegante", "2 cores: Anthracite e Blue", SELO])
par("TWOJEYS HEAVYWEIGHT SILVER LONG SLEEVE", XS_XL, "Vintage White", "4710251_Heavyweight_Silver_Longsleeve_Vintage_White_1A.jpg", "Black", "4710800_Heavyweight_Silver_Longsleeve_Black_1A.jpg",
    "Camiseta manga longa heavyweight da TwoJeys em algodao encorpado, caimento estruturado e toque premium. Disponivel em duas cores.",
    ["Manga longa heavyweight", "Algodao encorpado, toque premium", "2 cores: Vintage White e Black", SELO])
par("TWOJEYS HERRINGBONE CARGO PANTS", ["28", "30", "32", "34", "36"], "Beige", "FT003_bd5e4e14-c800-46d2-8ebb-208cf884a2c2.jpg", "Purple", "FT005_24a6fd1a-f7a1-45fb-a87c-a5c7b28de233.jpg",
    "Calca cargo da TwoJeys em tecido herringbone, com bolsos laterais utilitarios e caimento moderno. Disponivel em duas cores.",
    ["Calca cargo, tecido herringbone", "Bolsos laterais utilitarios", "2 cores: Beige e Purple", SELO])
par("TWOJEYS ENAMELED ICON BRACELET", CM, "Black", "FT041_fb6cbce4-8582-4755-ac08-88fcaefeb60e.jpg", "Blue", "FT039_f96e921b-17e6-483b-bb19-ec43526ad93c.jpg",
    "Pulseira da TwoJeys com icone esmaltado, em prata com acabamento premium e fecho seguro. Disponivel em duas cores.",
    ["Pulseira em prata com icone esmaltado", "Acabamento premium", "2 cores: Black e Blue", SELO], weight=0.1)

# ===== 28 UNICAS =====
# gorros / skullcaps / beanies
unico("TWOJEYS STERLING CREAM SKULLCAP", "Cream", ["4702318_Sterling_Cream_Skullcap_1A.jpg","Sterling_Cream_Skullcap_8.jpg","Sterling_Cream_Skullcap_12.jpg","4702318_Sterling_Cream_Skullcap_2B.jpg"], U,
    "Gorro skullcap da TwoJeys em malha macia e quentinha, caimento justo e etiqueta da marca. Acessorio essencial para o inverno.",
    ["Gorro skullcap em malha macia","Caimento justo e confortavel","Etiqueta da marca",SELO], 0.2)
unico("TWOJEYS SHOOTING STARS BEANIE", "\u00danico", ["4697800_Shooting_Stars_Beanie_1A.jpg","Hats-57.jpg","Hats-58.jpg","4697800_Shooting_Stars_Beanie_2B.jpg"], U,
    "Gorro beanie da TwoJeys com bordado de estrelas, malha macia e caimento confortavel. Toque final para qualquer look.",
    ["Gorro beanie com bordado de estrelas","Malha macia e quentinha","Caimento confortavel",SELO], 0.2)
unico("TWOJEYS FISHERMAN GREY BEANIE", "Grey", ["4698802_Fisherman_Grey_Beanie_1A.jpg","Hats-29.jpg","Hats-31.jpg","4698802_Fisherman_Grey_Beanie_2B.jpg"], U,
    "Gorro fisherman da TwoJeys em malha canelada cinza, caimento curto e estilo marinheiro. Peca versatil para o dia a dia.",
    ["Gorro fisherman canelado","Caimento curto, estilo marinheiro","Cor cinza",SELO], 0.2)
unico("TWOJEYS POPCORN KNIT BLACK BEANIE", "Black", ["4700800_Popcorn_Knit_Black_Beanie_1A.jpg","Popcorn_Knit_Black_Beanie_1.jpg","Popcorn_Knit_Black_Beanie_3.jpg","4700800_Popcorn_Knit_Black_Beanie_2B.jpg"], U,
    "Gorro da TwoJeys em malha popcorn preta, textura marcante e toque macio. Acessorio quentinho e estiloso.",
    ["Gorro em malha popcorn","Textura marcante, toque macio","Cor preta",SELO], 0.2)
unico("TWOJEYS REVERSIBLE FLEECE SKULLCAP", "\u00danico", ["4699004_Reversible_Fleece_Skullcap_1A.jpg","FT053_ce410cc9-2f55-405c-814d-3b1b3dd5210a.jpg","Hats-42.jpg","Hats-44.jpg"], U,
    "Gorro skullcap reversivel da TwoJeys em fleece macio, dois visuais em uma peca so. Quentinho e pratico.",
    ["Gorro skullcap reversivel","Fleece macio e quentinho","Dois visuais em um",SELO], 0.2)
unico("TWOJEYS ICON CAMO VISOR SKULLCAP", "Camo", ["4703004_Icon_Camo_Visor_Skullcap_1A.jpg","Hats-65.jpg","Hats-69.jpg","4703004_Icon_Camo_Visor_Skullcap_2B.jpg"], U,
    "Gorro com aba da TwoJeys em estampa camuflada, malha macia e icone da marca. Estilo urbano e funcional.",
    ["Gorro com aba (visor)","Estampa camuflada","Icone da marca",SELO], 0.2)
unico("TWOJEYS FISHERMAN BLACK VISOR BEANIE", "Black", ["4704800_Fisherman_Black_Visor_Beanie_1A.jpg","4704800_Fisherman_Black_Visor_Beanie_3C.jpg","4704800_Fisherman_Black_Visor_Beanie_2B.jpg"], U,
    "Gorro fisherman com aba da TwoJeys em preto, malha canelada e caimento curto. Estilo marinheiro moderno.",
    ["Gorro fisherman com aba","Malha canelada, caimento curto","Cor preta",SELO], 0.2)
# bones / caps
unico("TWOJEYS STUDDED CAMO DOGEAR", "Camo", ["FT013_24897da4-f568-4df3-a102-73f5e73c166d.jpg","FT014_3e7ef2d4-a8dc-49ec-9185-f6613206671d.jpg","Hats-186.jpg","Hats-190.jpg"], U,
    "Bone dogear da TwoJeys em estampa camuflada com tachas, aba estruturada e ajuste traseiro. Acabamento premium.",
    ["Bone dogear com tachas","Estampa camuflada","Ajuste traseiro",SELO], 0.2)
unico("TWOJEYS PATCHES BLACK CAP", "Black", ["FT018_cf0dc852-c621-463d-ad69-e3a6fcd21038.jpg","FT022_a4e9ab04-6769-4590-81c5-ce5efc3401e1.jpg","FT021_46d17071-0e85-467a-bc5d-669976a0dc12.jpg","FT020_04918332-5837-4a43-8d13-ace318b0d448.jpg"], U,
    "Bone preto da TwoJeys com patches aplicados, aba curva e ajuste traseiro. Peca statement para o look urbano.",
    ["Bone com patches aplicados","Aba curva, ajuste traseiro","Cor preta",SELO], 0.2)
unico("TWOJEYS STERLING CAP NAVY", "Navy", ["FT011_6cefa88d-4d5a-4eab-bf9d-11e11c3ecb26.jpg","FT014_e1a116d0-0a83-4f3f-8a09-eddfc58804d4.jpg","FT013_e94cefa2-1345-4899-b3a1-d0bccbc4976a.jpg","FT012_0792c641-af04-489f-8528-3a70447ee1b4.jpg"], U,
    "Bone da TwoJeys em azul navy com bordado da marca, aba curva e ajuste traseiro. Classico e versatil.",
    ["Bone com bordado da marca","Aba curva, ajuste traseiro","Cor navy",SELO], 0.2)
unico("TWOJEYS SCRIPTED A-FRAME CAP NAVY", "Navy", ["FT022_fab24a2e-7efe-4aea-973d-14c174a6bda2.jpg","FT026_5afb8f30-e5f1-4572-a967-af1c18187544.jpg","FT025_4acd8124-53e7-479c-b89c-d6d90f9f0931.jpg","FT024_6ffe005f-ec51-4184-b3f1-0cea002fddbc.jpg"], U,
    "Bone A-frame da TwoJeys em navy com lettering bordado, estrutura alta e ajuste traseiro. Estilo retro-esportivo.",
    ["Bone A-frame com lettering bordado","Estrutura alta","Cor navy",SELO], 0.2)
unico("TWOJEYS 02 SIBERIAN CAMO GUERRILLA CAP", "Camo", ["4696004_02_Siberian_Camo_Guerrilla_Cap_1A.jpg","4696004_02_Siberian_Camo_Guerrilla_Cap_2B.jpg","02_Siberian_Camo_Guerrilla_Cap_10.jpg"], U,
    "Bone guerrilla da TwoJeys em camuflado siberiano, aba estruturada e aplicacao da marca. Pegada militar urbana.",
    ["Bone guerrilla camuflado","Aba estruturada","Aplicacao da marca",SELO], 0.2)
unico("TWOJEYS CAMERA CREW CAP", "\u00danico", ["Camera_Crew_Cap_embroidered.jpg","4695802_Camera_Crew_Cap_5E.jpg","4695802_Camera_Crew_Cap_4D.jpg","4695802_Camera_Crew_Cap_3C.jpg"], U,
    "Bone crew da TwoJeys com bordado camera, aba curva e ajuste traseiro. Acabamento premium para o uso diario.",
    ["Bone crew com bordado","Aba curva, ajuste traseiro","Acabamento premium",SELO], 0.2)
# joias - colares
unico("TWOJEYS UNBALANCED SIGNATURE NECKLACE", "Prata", ["FT047_b4357c38-b231-4f58-8981-b58f009cf192.jpg","FT048_5ec2f648-c223-4941-be11-ca965794ce10.jpg"], U,
    "Colar signature da TwoJeys em prata com design assimetrico e pingente marcante. Peca statement de acabamento premium.",
    ["Colar signature em prata","Design assimetrico, pingente marcante","Fecho seguro",SELO], 0.1)
unico("TWOJEYS INTERLINKED SUPERSTAR NECKLACE", "Prata", ["FT049_646c453c-2a44-4b91-90da-9db3a33a582a.jpg","FT050_fb91af88-8622-4c50-a95f-bc0ac4da3264.jpg"], U,
    "Colar superstar da TwoJeys em prata com elos entrelacados e pingente estrela. Design marcante e acabamento polido.",
    ["Colar superstar em prata","Elos entrelacados, pingente estrela","Acabamento polido",SELO], 0.1)
unico("TWOJEYS CUFFED HORSESHOES NECKLACE", "Prata", ["4532006_Cuffed_Horseshoes_Necklace_1A_69af879c-50ed-4a94-a882-15759f5a473f.jpg","4532006_Cuffed_Horseshoes_Necklace_2B_7582e1f5-7845-4301-8a7d-8d7d87ae122e.jpg","Cuffed_Horses_Necklace-_23.jpg","Cuffed_Horses_Necklace-_27.jpg"], U,
    "Colar da TwoJeys em prata com pingente de ferradura, simbolo de sorte, acabamento polido e fecho seguro.",
    ["Colar em prata com pingente de ferradura","Simbolo de sorte","Acabamento polido",SELO], 0.1)
# joias - brincos
unico("TWOJEYS CUBAN HOOP", "Prata", ["4511006_Cuban_Hoop_1A.jpg","Cuban_Hoop_Earring-_12.jpg","Cuban_Hoop_Earring-_19.jpg"], U,
    "Brinco de argola cubana da TwoJeys em prata com elos trabalhados e acabamento premium. Design marcante e versatil.",
    ["Brinco de argola cubana em prata","Elos trabalhados","Acabamento premium",SELO], 0.05)
unico("TWOJEYS ALL-OVER CUBAN LINK EARRINGS", "Prata", ["4508006_All-over_Cuban_Link_Earrings_1A.jpg","All-over_Cuban_Link_Earrings_5.jpg","All-over_Cuban_Link_Earrings_6.jpg"], U,
    "Brincos cuban link all-over da TwoJeys em prata, com elos cubanos e brilho marcante. Elevam qualquer producao.",
    ["Brincos cuban link em prata","Elos cubanos, brilho marcante","Acabamento premium",SELO], 0.05)
unico("TWOJEYS ORNAMENTAL CUBAN LINK EARRINGS", "Prata", ["4507006_Ornamental_Cuban_Link_Earrings_1A_69d25735-5096-4ff3-8bac-343fc468c6a7.jpg"], U,
    "Brincos ornamentais cuban link da TwoJeys em prata com detalhes trabalhados e acabamento polido. Design statement.",
    ["Brincos cuban link ornamentais em prata","Detalhes trabalhados","Acabamento polido",SELO], 0.05)
# joias - aneis
unico("TWOJEYS ACE RING", "Prata", ["FT003_c1775a03-9f1b-449f-935b-fc5ba194f2c0.jpg","FT004_93f8c055-5ac0-4ca4-9591-a9d769d22a81.jpg"], RING,
    "Anel Ace da TwoJeys em prata com design assinatura robusto e acabamento premium. Disponivel em varias numeracoes.",
    ["Anel em prata, design assinatura","Acabamento robusto e premium","Varias numeracoes",SELO], 0.05)
unico("TWOJEYS BRONCO SIGNET", "Prata", ["4504006_Bronco_Signet_1A_ff3ebee7-df40-4dcc-ac82-d9c879598f56.jpg","Rings-38.jpg","Rings-36.jpg","4504006_Bronco_Signet_2B_36311511-f55e-4b28-afd4-76a1e9ebffbd.jpg"], RING,
    "Anel signet Bronco da TwoJeys em prata com face gravada e presenca marcante. Disponivel em varias numeracoes.",
    ["Anel signet em prata","Face gravada, presenca marcante","Varias numeracoes",SELO], 0.05)
# joias - pulseiras
unico("TWOJEYS INTERLINKED SUPERSTAR BRACELET", "Prata", ["FT045_48059a5a-571c-4582-9c2e-683c7d9f4b8b.jpg","FT046_589064e2-43f2-4f26-bea3-6fa1fcda24e9.jpg"], CM,
    "Pulseira superstar da TwoJeys em prata com elos entrelacados e pingente estrela, fecho seguro e acabamento polido.",
    ["Pulseira superstar em prata","Elos entrelacados, pingente estrela","Fecho seguro",SELO], 0.1)
unico("TWOJEYS BELT BRACELET", "Prata", ["4531006_Belt_Bracelet_1A_665ed47e-e75f-4627-b960-17efcce72f51.jpg","Rings-43_cbd7e213-059c-4067-8a1b-ae3f1b4e96d9.jpg","Rings-42_d93cf922-d4b6-4c6e-857f-9ad5f4a0c810.jpg","4531006_Belt_Bracelet_2B_26acee99-cca3-4135-9dd9-bb1c5d6348ab.jpg"], U,
    "Pulseira belt da TwoJeys em prata inspirada em fivela de cinto, com acabamento premium e visual marcante.",
    ["Pulseira em prata estilo fivela","Acabamento premium","Visual marcante",SELO], 0.1)
# moletom / jaquetas / camisetas unicas
unico("TWOJEYS STARLINE ZIPPER BLACK", "Black", ["FT003_1_9bc1f3bd-a4f1-4454-b2f9-8abacc64853d.jpg","FT004_1_19d7e8d8-0664-47f2-a271-c879b1178e79.jpg","Starline_Zipper_Black-_27.jpg","Starline_Zipper_Black-_35.jpg"], XS_XL,
    "Moletom com ziper da TwoJeys em preto, felpado por dentro, gola alta e aplicacao da marca. Caimento confortavel.",
    ["Moletom com ziper, felpado","Gola alta, caimento confortavel","Cor preta",SELO], 0.5)
unico("TWOJEYS ROYAL STARS ZIPPER ASH", "Ash", ["RoyalStarsZipperAsh_Front.jpg","RoyalStarsZipperAsh_Back.jpg"], ["S"],
    "Jaqueta com ziper da TwoJeys na cor ash, com bordado de estrelas e caimento moderno. Acabamento premium.",
    ["Jaqueta com ziper frontal","Bordado de estrelas","Cor ash",SELO], 0.5)
unico("TWOJEYS PIGEON ZIPPER BROWN", "Brown", ["PigeonZipperBrown_Front.jpg","PigeonZipperBrown_Back.jpg"], ["XS","S","M","L"],
    "Jaqueta com ziper da TwoJeys na cor marrom, com design Pigeon assinatura e caimento moderno. Acabamento premium.",
    ["Jaqueta com ziper frontal","Design Pigeon assinatura","Cor marrom",SELO], 0.5)
unico("TWOJEYS STARS DON'T LIE TEE BLACK", "Black", ["4564800_Stars_Don_t_lie_Tee_Black_1A.jpg","4564800_Stars_Don_t_lie_Tee_Black_2B.jpg","Stars_Don_t_Lie_Tee_Black-_76.jpg","Stars_Don_t_Lie_Tee_Black-_69.jpg"], XS_XL,
    "Camiseta da TwoJeys em algodao preto com estampa Stars Don't Lie e caimento regular. Toque macio e versatil.",
    ["Camiseta em algodao, caimento regular","Estampa Stars Don't Lie","Cor preta",SELO], 0.3)
unico("TWOJEYS BASIC WAFFLE LONG SLEEVE ORANGE", "Orange", ["3253615_Basic_Waffle_Long_Sleeve_Orange_1A.jpg","3253615_Basic_Waffle_Long_Sleeve_Orange_2B.jpg","Basic_Waffle_Long_Sleeve_Orange-_39.jpg","Basic_Waffle_Long_Sleeve_Orange-_49.jpg"], XS_XL,
    "Camiseta manga longa da TwoJeys em malha waffle laranja, textura marcante e caimento confortavel. Toque macio.",
    ["Manga longa em malha waffle","Textura marcante, caimento confortavel","Cor laranja",SELO], 0.3)

json.dump(out, open("/home/claude/nuvemshop-stock-sync/twojeys.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
nc = sum(1 for p in out if p.get("color_variants"))
print(f"{len(out)} anuncios ({nc} pares 2-cores, {len(out)-nc} unicos) | cat {CAT} | preco R$ {PRECO:.0f}")
