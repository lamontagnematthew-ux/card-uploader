import csv
hdr=open('uploads/b11-add.csv',encoding='utf-8').readline().rstrip('\n').split(',')
B='https://raw.githubusercontent.com/lamontagnematthew-ux/card-uploader/main/photos/A1/'
def pics(k,extra=False):
    s=B+k+'-front.jpg|'+B+k+'-back.jpg'
    return s+('|'+B+k+'-front2.jpg' if extra else '')
PRE='Sv: Prismatic Evolutions'
cards=[
('Torchic RC5/RC25 Radiant Collection Holo Legendary Treasures Pokemon TCG LP','5.49',1,'torchic-rc5-rc25-ltr','400015','Torchic','Torchic','RC5/RC25','Legendary Treasures','Common','Basic','60','Fire','Kanako Eo','2013','Holo','Pokémon','42347964010',True,'Legendary Treasures Radiant Collection','Lightly Played'),
('Litleo 015/131 Poke Ball Pattern Common Prismatic Evolutions Pokemon TCG NM','1.79',2,'litleo-015-131-pre-poke-ball','400010','Litleo','Litleo','015/131',PRE,'Common','Basic','70','Fire','Whisker','2025','Reverse Holo','Pokémon','42347962010',False,'Prismatic Evolutions','Near Mint'),
('Munkidori 044/131 Poke Ball Pattern Rare Prismatic Evolutions Pokemon TCG NM','1.79',1,'munkidori-044-131-pre-poke-ball','400010','Munkidori','Munkidori','044/131',PRE,'Rare','Basic','110','Psychic','kodama','2025','Reverse Holo','Pokémon','42347962010',False,'Prismatic Evolutions','Near Mint'),
('Briar 100/131 Poke Ball Pattern Uncommon Prismatic Evolutions Pokemon TCG NM','1.79',1,'briar-100-131-pre-poke-ball','400010','Briar','Briar','100/131',PRE,'Uncommon','','','','Naoki Saito','2025','Reverse Holo','Trainer','42347962010',False,'Prismatic Evolutions','Near Mint'),
('Dreepy 071/131 Poke Ball Pattern Common Prismatic Evolutions Pokemon TCG NM','1.79',1,'dreepy-071-131-pre-poke-ball','400010','Dreepy','Dreepy','071/131',PRE,'Common','Basic','70','Dragon','Scav','2025','Reverse Holo','Pokémon','42347962010',False,'Prismatic Evolutions','Near Mint'),
("Professor's Research Rowan 124/131 Poke Ball Pattern Prismatic Evolutions NM",'1.79',1,'professors-research-rowan-124-131-pre-poke-ball','400010',"Professor's Research","Professor Rowan",'124/131',PRE,'Common','','','','Teeziro','2025','Reverse Holo','Trainer','42347962010',False,'Prismatic Evolutions','Near Mint'),
('Dusclops 036/131 Master Ball Pattern Common Prismatic Evolutions Pokemon TCG NM','1.99',1,'dusclops-036-131-pre-master-ball','400010','Dusclops','Dusclops','036/131',PRE,'Common','Stage 1','90','Psychic','Aya Kusube','2025','Reverse Holo','Pokémon','42347962010',False,'Prismatic Evolutions','Near Mint'),
]
rows=[]
for c in cards:
    t,pr,q,k,cd,nm,ch,no,st,ra,stg,hp,ty,il,yr,fin,ct,sc,ex,sd,cw=c
    assert len(t)<=80,(t,len(t))
    pat='' if 'Radiant' in t else (' Master Ball Pattern' if 'Master' in t else ' Poke Ball Pattern')
    desc=f"{nm} {no} {ra}{pat} from Pokemon TCG: {sd}. English, ungraded, {cw}. The photos show the exact card you will receive (front and back). Ships in a penny sleeve and toploader."
    v=dict(zip(hdr,['']*len(hdr)))
    v.update({hdr[0]:'Add','CustomLabel':'A1','Category':'183454','StoreCategory':sc,'Title':t,'StartPrice':pr,'Quantity':str(q),'PicURL':pics(k,ex),'ConditionID':'4000','CD:Card Condition - (ID: 40001)':cd,'Description':desc,'Format':'FixedPrice','Duration':'GTC','Location':'Saint Clair, MI','PostalCode':'48079','ShippingProfileName':'Under $20 - Free Shipping','ReturnProfileName':'No Return Accepted (274946871012)','PaymentProfileName':'eBay Managed Payments (274946873012) Copy','BestOfferEnabled':'0','PackageLength':'11','PackageWidth':'6','PackageDepth':'1','WeightMajor':'0','WeightMinor':'1','C:Game':'Pokémon TCG','C:Card Type':ct,'C:Language':'English','C:Manufacturer':'The Pokémon Company','C:Franchise':'Pokémon','C:Card Size':'Standard','C:Material':'Card Stock','C:Age Level':'6+','C:Autographed':'No','C:Customized':'No','C:Vintage':'No','C:Graded':'No','C:Country of Origin':'United States','C:Finish':fin,'C:Card Name':nm,'C:Character':ch,'C:Card Number':no,'C:Set':st,'C:Rarity':ra,'C:Stage':stg,'C:HP':hp,'C:Type':ty,'C:Illustrator':il,'C:Year Manufactured':yr})
    rows.append([v[h] for h in hdr])
with open('uploads/a1-dec5-add.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(hdr);w.writerows(rows)
print(len(rows),'rows ok')
