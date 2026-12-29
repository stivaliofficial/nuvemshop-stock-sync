# -*- coding: utf-8 -*-
"""VIVIENNE WESTWOOD novidades (cat 42805671). 12 anuncios, 1 por cor.
Formula EUR*6.5+4697 final 7. Titulo VIVIENNE WESTWOOD + peca + cor MAIUSCULO. Desc PT 3a pessoa. Todas as fotos.
Roupa: letras mantidas (S/M/L); numerica IT->BR = IT-2; UK->BR = UK+30. So tamanhos em estoque. Bolsas/joias = Unico."""
import json, re
from decimal import Decimal
CAT=42805671
def round7(x):
    n=int(round(x));off=(n-7)%10;low=n-off;high=low+10
    return float(low if (n-low)<=(high-n) else high)
def preco(eur): return round7(float(Decimal(str(eur))*Decimal("6.5")+Decimal(4697)))
def titulo(name,color): return ("VIVIENNE WESTWOOD "+name+" "+color).upper().replace("-"," ").replace("."," ").replace("  "," ").replace("  "," ").strip()
def img(u): return re.sub(r"\?.*$","",u)+"?sw=1200&sh=1600&sm=fit&q=85"
D="https://www.viviennewestwood.com/dw/image/v2/BJGV_PRD/on/demandware.static/-/Sites-viviennewestwood-master-catalog/default/"
out=[]
def add(name,color,eur,sizes,imgs,desc,bullets,seo_t,seo_d,weight):
    out.append({"name":titulo(name,color),"brand":"Vivienne Westwood","marca_header":"VIVIENNE WESTWOOD","secao":"DETALHES",
        "color":color,"price_brl":preco(eur),"images":[img(u) for u in imgs],"imagens_por_url":True,
        "descricao":desc,"caimento_material":bullets,"seo_title":seo_t[:70],"seo_description":seo_d[:160],
        "tags":["vivienne westwood","importado"],"sizes":sizes,"category_id":CAT,"weight":weight,"stock":1})

add("Three Row Pearl Bas Relief Choker","Platinum Pearl Crystal",510,["\u00danico"],
 [D+"dwf6bacbf2/images/63030007-02P127-CN_PLATINUM-PEARL-CRYSTAL_000_large.jpg",D+"dwa2fae607/images/63030007-02P127-CN_PLATINUM-PEARL-CRYSTAL_001_large.jpg"],
 "Apresentado pela primeira vez na iconica colecao 'Portrait' de 1990, o choker Three Row Pearl Bas Relief da Vivienne Westwood se inspira na joalheria classica de perolas, unindo a estetica punk a influencias historicas. Traz um orb central em bas relief adornado com cristais brancos.",
 ["Tres fileiras de perolas","Orb central em bas relief com cristais brancos","Inspiracao na colecao Portrait (1990)"],
 "Vivienne Westwood Three Row Pearl Bas Relief Choker","Choker Vivienne Westwood Three Row Pearl Bas Relief com orb central e cristais. Original, importado, ate 12x na Stivali.",0.2)

add("Man. Mini Bas Relief Pearl Necklace","Platinum Cream Pearl Crystal",210,["\u00danico"],
 [D+"dwf3a928a4/images/63010100-02P104-CN_PLATINUM-CREAM-Pearl-CRYSTAL_001_large.jpg",D+"dweda4c808/images/63010100-02P104-CN_PLATINUM-CREAM-Pearl-CRYSTAL_002_large.jpg"],
 "As perolas sao um elemento essencial da iconografia da Vivienne Westwood. O colar Man. Mini Bas Relief Pearl traz uma corrente de perolas de vidro com um orb achatado cravejado de cristais no centro do design.",
 ["Corrente de perolas de vidro","Orb achatado cravejado de cristais","Iconografia Vivienne Westwood"],
 "Vivienne Westwood Man. Mini Bas Relief Pearl Necklace","Colar Vivienne Westwood Mini Bas Relief Pearl com orb de cristais. Original, importado, ate 12x na Stivali.",0.2)

add("Worlds End Swing Dress","Sex",385,["S","M","L"],
 [D+"dw2ae3e186/images/3101000H-C006D-_SEX_001_large.jpg",D+"dw301a0f22/images/3101000H-C006D-_SEX_002_large.jpg"],
 "O vestido Worlds End Swing da Vivienne Westwood e decorado com o motivo Union Jack caracteristico da marca nas mangas e nas costas. Traz o emblema de caveira e ossos cruzados e o slogan 'Too Fast to Live, Too Young to Die', retirado da fachada da iconica boutique da marca, hoje conhecida como Worlds' End.",
 ["Motivo Union Jack nas mangas e costas","Emblema caveira e ossos cruzados","Slogan 'Too Fast to Live, Too Young to Die'"],
 "Vivienne Westwood Worlds End Swing Dress - Vestido","Vestido Vivienne Westwood Worlds End Swing com Union Jack e emblema caveira. Original, importado, ate 12x na Stivali.",0.7)

add("Mini Sunday Dress","Shiny Blue Brown",1045,["36","38","42","44"],
 [D+"dw9856cfcd/images/1101039H-W01JF-_SHINY-BLUE-BROWN_000_large.jpg",D+"dw4045fd5c/images/1101039H-W01JF-_SHINY-BLUE-BROWN_002_large.jpg",D+"dw62bab224/images/1101039H-W01JF-_SHINY-BLUE-BROWN_003_large.jpg",D+"dwa970a598/images/1101039H-W01JF-_SHINY-BLUE-BROWN_004_large.jpg",D+"dw4b138a2a/images/1101039H-W01JF-_SHINY-BLUE-BROWN_005_large.jpg"],
 "Inspirado no 'Sunday dress' original da Vivienne Westwood, o Mini Sunday dress tem silhueta mini com formato inspirado em corset. Nesta temporada, e reinterpretado no tartan brilhante 'Buchanan', o tartan do cla Buchanan, de heranca escocesa.",
 ["Silhueta mini inspirada em corset","Tartan brilhante 'Buchanan'","Reinterpretacao do Sunday dress original"],
 "Vivienne Westwood Mini Sunday Dress - Vestido","Vestido Vivienne Westwood Mini Sunday em tartan Buchanan, formato corset. Original, importado, ate 12x na Stivali.",0.7)

add("Doll Dress","Pearl White",5310,["36","38","40","42"],
 [D+"dw856c75e2/images/O110103AS-W00BF-_PEARL-WHITE_001_large.jpg",D+"dw1be7a22d/images/O110103AS-W00BF-_PEARL-WHITE_002_large.jpg",D+"dw36e1af76/images/O110103AS-W00BF-_PEARL-WHITE_003_large.jpg",D+"dwa6bb244c/images/O110103AS-W00BF-_PEARL-WHITE_004_large.jpg",D+"dwbea03865/images/O110103AS-W00BF-_PEARL-WHITE_005_large.jpg",D+"dwb1b4d4ae/images/O110103AS-W00BF-_PEARL-WHITE_006_large.jpg"],
 "Inspirado no vestido Doll de alta-costura cravejado de cristais da Vivienne Westwood, o Doll dress com corset e reinterpretado nesta temporada em cetim de seda double georgette branco, com brilho perolado e acabamento sutilmente fosco. Tem decote assimetrico de um ombro so, drapeado, com franzidos que descem para a saia criando volume.",
 ["Corset com cetim de seda double georgette","Decote assimetrico de um ombro","Franzidos criando volume na saia","Brilho perolado"],
 "Vivienne Westwood Doll Dress - Vestido de Festa","Vestido Vivienne Westwood Doll com corset em cetim de seda, decote assimetrico. Original, importado, ate 12x na Stivali.",0.9)

add("Mona Corset","Grey Multi",1145,["36","38","40","42","44","46"],
 [D+"dw98d82cfc/images/1505001F-W01QP-_GREY-MULTI_001_large.jpg",D+"dweea54c2f/images/1505001F-W01QP-_GREY-MULTI_002_large.jpg",D+"dwad35fd07/images/1505001F-W01QP-_GREY-MULTI_003_large.jpg",D+"dwb3168dc3/images/1505001F-W01QP-_GREY-MULTI_004_large.jpg",D+"dwdc8424db/images/1505001F-W01QP-_GREY-MULTI_005_large.jpg"],
 "Inspirado no espirito da Vivienne Westwood de levar a tradicao ao futuro, o corset Mona remete a simplicidade da corseteria do fim do seculo XIX, com silhueta de barbatanas internas e o motivo arquivistico Micro Madras check. Tem paineis laterais em mesh transparente, decote amplo arredondado e o orb bordado no centro.",
 ["Silhueta com barbatanas internas","Motivo arquivistico Micro Madras check","Paineis laterais em mesh transparente","Orb bordado no centro"],
 "Vivienne Westwood Mona Corset - Corset","Corset Vivienne Westwood Mona com Micro Madras check e paineis em mesh. Original, importado, ate 12x na Stivali.",0.5)

add("Yasmine Medium Archive Handbag","Multi",430,["\u00danico"],
 [D+"dwc3902cc2/images/4702000CW-C009M-_MULTI_001_large.jpg",D+"dwfc0b700f/images/4702000CW-C009M-_MULTI_002_large.jpg",D+"dw5443bf2b/images/4702000CW-C009M-_MULTI_003_large.jpg",D+"dwd67a58c1/images/4702000CW-C009M-_MULTI_004_large.jpg",D+"dw850cdd35/images/4702000CW-C009M-_MULTI_005_large.jpg",D+"dw47dd71e5/images/4702000CW-C009M-_MULTI_006_large.jpg",D+"dw104acfd0/images/4702000CW-C009M-_MULTI_007_large.jpg"],
 "A bolsa Yasmine Medium Archive da Vivienne Westwood se inspira no rico arquivo da marca, em patchwork de motivos de camisaria Oxford de algodao contrastantes. A silhueta macia traz um orb polido em bas-relief na frente e o forro jacquard com o orb caracteristico.",
 ["Patchwork de camisaria Oxford de algodao","Orb polido em bas-relief na frente","Forro jacquard com orb caracteristico"],
 "Vivienne Westwood Yasmine Medium Archive Handbag Multi","Bolsa Vivienne Westwood Yasmine Archive em patchwork Oxford com orb. Original, importado, ate 12x na Stivali.",0.9)

add("Yasmine Medium Archive Handbag","Fraser Pink",450,["\u00danico"],
 [D+"dw0beea20c/images/4702000CW-W01JA-_FRASER-PINK_001_large.jpg",D+"dw8ad3d931/images/4702000CW-W01JA-_FRASER-PINK_002_large.jpg",D+"dw06f7f77e/images/4702000CW-W01JA-_FRASER-PINK_003_large.jpg",D+"dw116bf3cc/images/4702000CW-W01JA-_FRASER-PINK_004_large.jpg",D+"dwe01d48c5/images/4702000CW-W01JA-_FRASER-PINK_005_large.jpg"],
 "A bolsa Yasmine Medium Archive da Vivienne Westwood e reinterpretada no tartan rosa 'Fraser' desta temporada, em homenagem a heranca escocesa. Nomeada em referencia a estilista francesa Yasmine Eslami, abre revelando o forro 'Union Jack' caracteristico, introduzido na colecao 'Anglomania' outono-inverno 2002.",
 ["Tartan rosa 'Fraser'","Forro 'Union Jack' caracteristico","Orb em bas-relief na frente"],
 "Vivienne Westwood Yasmine Medium Archive Handbag Pink","Bolsa Vivienne Westwood Yasmine Archive em tartan Fraser rosa com forro Union Jack. Original, importado, ate 12x na Stivali.",0.9)

add("Granny Frame Purse","Radish Red",300,["\u00danico"],
 [D+"dwa211e704/images/4B010007W-L0098-_RADISH-RED_001_large.jpg",D+"dw14457caf/images/4B010007W-L0098-_RADISH-RED_002_large.jpg",D+"dw84e12c5e/images/4B010007W-L0098-_RADISH-RED_003_large.jpg",D+"dw920ea86a/images/4B010007W-L0098-_RADISH-RED_004_large.jpg",D+"dwdb030d14/images/4B010007W-L0098-_RADISH-RED_005_large.jpg"],
 "A carteira Granny Frame da Vivienne Westwood e reinterpretada nesta temporada em couro com relevo croco. Inspirada nos porta-moedas do inicio do seculo XX, tem design estruturado com ferragens polidas, fecho de pressao tipo kiss-lock, alcas superiores delicadas e alca de corrente removivel.",
 ["Couro com relevo croco","Fecho kiss-lock com ferragens polidas","Alcas superiores + alca de corrente removivel"],
 "Vivienne Westwood Granny Frame Purse Radish Red - Bolsa","Carteira Vivienne Westwood Granny Frame em couro croco vermelho, fecho kiss-lock. Original, importado, ate 12x na Stivali.",0.6)

add("Granny Frame Purse","Black",300,["\u00danico"],
 [D+"dwda04f714/images/4B010007W-L0098-_BLACK_001_large.jpg",D+"dw06f2c49e/images/4B010007W-L0098-_BLACK_002_large.jpg",D+"dwb3e2a81e/images/4B010007W-L0098-_BLACK_003_large.jpg",D+"dwdb8d0114/images/4B010007W-L0098-_BLACK_004_large.jpg",D+"dw51c1712f/images/4B010007W-L0098-_BLACK_005_large.jpg",D+"dw368c4638/images/4B010007W-L0098-_BLACK_006_large.jpg",D+"dwdad8e83d/images/4B010007W-L0098-_BLACK_007_large.jpg",D+"dw38c38598/images/4B010007W-L0098-_BLACK_008_large.jpg"],
 "A carteira Granny Frame da Vivienne Westwood e reinterpretada nesta temporada em couro com relevo croco. Inspirada nos porta-moedas do inicio do seculo XX, tem design estruturado com ferragens polidas, fecho de pressao tipo kiss-lock, alcas superiores delicadas e alca de corrente removivel.",
 ["Couro com relevo croco","Fecho kiss-lock com ferragens polidas","Alcas superiores + alca de corrente removivel"],
 "Vivienne Westwood Granny Frame Purse Black - Bolsa","Carteira Vivienne Westwood Granny Frame em couro croco preto, fecho kiss-lock. Original, importado, ate 12x na Stivali.",0.6)

add("Bettina Medium Handbag","Black",690,["\u00danico"],
 [D+"dw33c5b0f5/images/4702000YW-L002V-_BLACK_001_large.jpg",D+"dwcdd913c2/images/4702000YW-L002V-_BLACK_002_large.jpg",D+"dw1f1a17aa/images/4702000YW-L002V-_BLACK_003_large.jpg",D+"dw37d35f37/images/4702000YW-L002V-_BLACK_004_large.jpg",D+"dwc8582c7d/images/4702000YW-L002V-_BLACK_005_large.jpg",D+"dw9f9ca7ed/images/4702000YW-L002V-_BLACK_006_large.jpg",D+"dw58428aa6/images/4702000YW-L002V-_BLACK_007_large.jpg",D+"dw9b430f0d/images/4702000YW-L002V-_BLACK_008_large.jpg"],
 "A bolsa Bettina Medium da Vivienne Westwood e reinterpretada nesta temporada em couro polido, com tachas emoldurando a aba frontal, evocando a estetica punk da marca. Com ferragens inspiradas em bondage que remetem a iconica Betty bag, tem silhueta macia e detalhes de D-ring na base das alcas estruturadas.",
 ["Couro polido com tachas na aba frontal","Ferragens inspiradas em bondage","Detalhes de D-ring nas alcas estruturadas"],
 "Vivienne Westwood Bettina Medium Handbag Black - Bolsa","Bolsa Vivienne Westwood Bettina Medium em couro polido com tachas punk. Original, importado, ate 12x na Stivali.",0.9)

add("Bettina Medium Handbag With Charms","Black",840,["\u00danico"],
 [D+"dwda24e36b/images/47020014W-L00FS-_BLACK_001_large.jpg",D+"dw78f2ba2b/images/47020014W-L00FS-_BLACK_002_large.jpg",D+"dw48c4eab2/images/47020014W-L00FS-_BLACK_003_large.jpg",D+"dw6c3299dc/images/47020014W-L00FS-_BLACK_004_large.jpg",D+"dwdb4c484f/images/47020014W-L00FS-_BLACK_005_large.jpg",D+"dw477aeb7b/images/47020014W-L00FS-_BLACK_006_large.jpg"],
 "A bolsa Bettina Medium da Vivienne Westwood e feita em couro liso com acabamento brilhante e ferragens polidas inspiradas em bondage, que remetem a iconica Betty bag. A silhueta ganha um detalhe robusto de 'Toilet Chain', com amarracoes drawstring com letras e charms de inspiracao arquivistica.",
 ["Couro liso com acabamento brilhante","Ferragens inspiradas em bondage","Detalhe 'Toilet Chain' com charms arquivisticos"],
 "Vivienne Westwood Bettina Medium Handbag With Charms","Bolsa Vivienne Westwood Bettina Medium com charms e Toilet Chain, couro brilhante. Original, importado, ate 12x na Stivali.",0.9)

json.dump(out,open("/home/claude/nuvemshop-stock-sync/vivienne_novidades.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(out),"anuncios | cat",CAT)
for p in out: print("  R$",int(p["price_brl"]),"|",len(p["images"]),"fotos | tam:","/".join(p["sizes"]),"|",p["name"])
