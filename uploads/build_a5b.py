import csv
R='https://raw.githubusercontent.com/lamontagnematthew-ux/card-uploader/main/photos/A5B/'
pic=lambda n:R+n+'-front.jpg|'+R+n+'-back.jpg'
DESC='The photos are high-resolution scans of the exact card you will receive (front and back). Ships in a penny sleeve and toploader.'
common=['FixedPrice','GTC','Saint Clair, MI','48079','Under $20 - Free Shipping','No Return Accepted (274946871012)','eBay Managed Payments (274946873012) Copy','0','11','6','1','0','1']
A='Action(SiteID=US|Country=US|Currency=USD|Version=1193|CC=UTF-8)'
base=[A,'CustomLabel','Category','StoreCategory','Title','StartPrice','Quantity','PicURL','ConditionID','CD:Card Condition - (ID: 40001)','Description','Format','Duration','Location','PostalCode','ShippingProfileName','ReturnProfileName','PaymentProfileName','BestOfferEnabled','PackageLength','PackageWidth','PackageDepth','WeightMajor','WeightMinor']
P=['Greedent VMAX 218/264|Ultra Rare|Swsh08: Fusion Strike|Fusion Strike|1.79|greedent-vmax-218-264-fusion-strike|Greedent VMAX|Greedent|218/264|VMAX|320|Colorless|PLANETA Mochizuki|2021|42347964010',
 'Skeledirge ex SVP 081|Promo|Sv: Scarlet & Violet Promo|Scarlet & Violet Black Star Promo|3.89|skeledirge-ex-svp081-promo|Skeledirge ex|Skeledirge|SVP 081|Stage 2|340|Fire|5ban Graphics|2024|42347962010',
 'Gengar 057/198 Trick or Trade Stamp|Holo Rare|Swsh06: Chilling Reign|Chilling Reign (Trick or Trade)|1.79|gengar-057-198-chilling-reign-trick-or-trade|Gengar|Gengar|057/198|Stage 2|130|Psychic|Aya Kusube|2022|42347964010',
 'Regidrago V SWSH281|Promo|Swsh: Sword & Shield Promo|Sword & Shield Black Star Promo|1.79|regidrago-v-swsh281-promo|Regidrago V|Regidrago|SWSH281|Basic|220|Dragon|PLANETA Hiiragi|2023|42347964010',
 'Duraludon VMAX 123/203|Ultra Rare|Swsh07: Evolving Skies|Evolving Skies|1.79|duraludon-vmax-123-203-evolving-skies|Duraludon VMAX|Duraludon|123/203|VMAX|330|Dragon|PLANETA Mochizuki|2021|42347964010',
 'Melmetal V SWSH224|Promo|Swsh: Sword & Shield Promo|Sword & Shield Black Star Promo (Pokemon GO)|1.79|melmetal-v-swsh224-promo|Melmetal V|Melmetal|SWSH224|Basic|220|Metal|sadaji|2022|42347964010',
 'Gyarados VMAX 029/203|Ultra Rare|Swsh07: Evolving Skies|Evolving Skies|8.59|gyarados-vmax-029-203-evolving-skies|Gyarados VMAX|Gyarados|029/203|VMAX|330|Water|Shin Nagasawa|2021|42347964010']
ph=['C:Game','C:Card Type','C:Language','C:Manufacturer','C:Franchise','C:Card Size','C:Material','C:Age Level','C:Autographed','C:Customized','C:Vintage','C:Graded','C:Country of Origin','C:Finish','C:Card Name','C:Character','C:Card Number','C:Set','C:Rarity','C:Stage','C:HP','C:Type','C:Illustrator','C:Year Manufactured']
with open('uploads/a5b-pokemon.csv','w',newline='',encoding='utf-8') as f:
  w=csv.writer(f); w.writerow(base+ph)
  for p in P:
    tn,rar,st,setlong,pr,fn,cn,ch,no,stage,hp,typ,ill,yr,cat=p.split('|')
    title=f'{tn} {rar} {setlong.split(" (")[0]} Pokemon TCG NM'.replace('Promo Scarlet & Violet Black Star Promo','Scarlet & Violet Black Star Promo').replace('Promo Sword & Shield Black Star Promo','Sword & Shield Black Star Promo')
    assert len(title)<=80,title
    desc=f'{tn} {rar} from Pokemon TCG: {setlong}. English, ungraded, Near Mint. Holo. '+DESC
    w.writerow(['Add','A5','183454',cat,title,pr,'1',pic(fn),'4000','400010',desc]+common+['Pokémon TCG','Pokémon','English','The Pokémon Company','Pokémon','Standard','Card Stock','6+','No','No','No','No','United States','Holo',cn,ch,no,st,rar,stage,hp,typ,ill,yr])
    print(pr,title)
sh=['C:Sport','C:Player/Athlete','C:Team','C:League','C:Manufacturer','C:Set','C:Season','C:Card Number','C:Insert Set','C:Parallel/Variety','C:Rookie','C:Graded','C:Autographed','C:Card Size','C:Material','C:Vintage','C:Language','C:Country of Origin','C:Original/Licensed Reprint','C:Serial Numbered','C:Print Run']
S=[('2026 Topps Update Bubba Chandler US203 Gold 1337/2026 RC Rookie Debut Pirates NM','2.09','bubba-chandler-us203-topps-update','Bubba Chandler','Pittsburgh Pirates','US203','Gold','2026'),
   ('2026 Topps Update Justin Crawford US23 Ghost 06/99 RC Rookie Debut Phillies NM','2.99','justin-crawford-us23-topps-update','Justin Crawford','Philadelphia Phillies','US23','Ghost Foil','99')]
with open('uploads/a5b-sports.csv','w',newline='',encoding='utf-8') as f:
  w=csv.writer(f); w.writerow(base+sh)
  for t,pr,fn,pl,tm,no,par,run in S:
    assert len(t)<=80,t
    desc=t[:-3]+'. Serial numbered. Ungraded, Near Mint. '+DESC
    w.writerow(['Add','A5','261328','42353248010',t,pr,'1',pic(fn),'4000','400010',desc]+common+['Baseball',pl,tm,'Major League (MLB)','Topps','2026 Topps Update','2026',no,'',par,'Yes','No','No','Standard','Card Stock','No','English','United States','Original','Yes',run])
    print(pr,t,len(t))
