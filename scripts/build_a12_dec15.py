import csv
HDR = open('uploads/b11-add.csv', encoding='utf-8').readline().strip().split(',')
URL = 'https://raw.githubusercontent.com/lamontagnematthew-ux/card-uploader/main/photos/A12D15/'
BOX = ('<div style="border:2px solid #1e4fa3;background:#eef3fc;padding:12px;margin-top:14px;font-family:Arial">'
       '<b>Bundle and save</b><br>Buy 3 or more cards under $5 and get 10% off automatically at checkout.<br>'
       'Every card under $20 ships free, and they all ship together in one envelope.<br>'
       '<a href="https://www.ebay.com/str/cardsbymatthew">Shop the rest of my store: cards_by_matthew</a></div>')
base = dict(Category='183454', ConditionID='4000', Format='FixedPrice', Duration='GTC', Location='Saint Clair, MI',
    PostalCode='48079', ReturnProfileName='No Return Accepted (274946871012)', PaymentProfileName='eBay Managed Payments (274946873012) Copy',
    BestOfferEnabled='0', PackageLength='11', PackageWidth='6', PackageDepth='1', WeightMajor='0', WeightMinor='1', Quantity='1', CustomLabel='A12',
    **{'CD:Card Condition - (ID: 40001)': '400010', 'C:Language': 'English', 'C:Card Size': 'Standard', 'C:Material': 'Card Stock',
       'C:Age Level': '6+', 'C:Autographed': 'No', 'C:Customized': 'No', 'C:Graded': 'No'})
# stem, title, price, name, num, set, rarity, card type, finish, character, year
OP = [
 ('nico-robin-op18-031', 'Nico Robin OP18-031 Super Rare The Dominance of God One Piece Card Game NM', '2.49', 'Nico Robin', 'OP18-031', 'The Dominance of God', 'Super Rare', 'Character', 'Foil', 'Nico Robin', '2026'),
 ('monkey-d-luffy-op17-093', "Monkey.D.Luffy OP17-093 Super Rare The World's Strongest Warriors One Piece NM", '1.79', 'Monkey.D.Luffy', 'OP17-093', "The World's Strongest Warriors", 'Super Rare', 'Character', 'Foil', 'Monkey D. Luffy', '2026'),
 ('shanks-op16-006', 'Shanks OP16-006 Common The Time of Battle One Piece Card Game NM', '1.79', 'Shanks', 'OP16-006', 'The Time of Battle', 'Common', 'Character', 'Non-Foil', 'Shanks', ''),
 ('don-luffy-and-loki-gold-op17', "DON!! Card Luffy and Loki Gold Alt Art World's Strongest Warriors One Piece NM", '11.19', 'DON!! Card (Luffy and Loki) (Gold)', '', "The World's Strongest Warriors", 'DON!!', 'DON!!', 'Foil', 'Monkey D. Luffy', '2026'),
]
PK = [  # stem, name, char, num, set, rar, stage, hp, type, ill, yr, price, storecat
 ('lt-surges-pikachu-84-132-gym-challenge', "Lt. Surge's Pikachu", 'Pikachu', '84/132', 'Gym Challenge', 'Common', 'Basic', '40', 'Lightning', 'Atsuko Nishida', '2000', '14.99', '42347960010'),
 ('blaines-mankey-63-132-gym-challenge', "Blaine's Mankey", 'Mankey', '63/132', 'Gym Challenge', 'Common', 'Basic', '40', 'Fighting', 'Atsuko Nishida', '2000', '3.69', '42347960010'),
 ('pikachu-58-102-base-set', 'Pikachu', 'Pikachu', '58/102', 'Base Set', 'Common', 'Basic', '40', 'Lightning', 'Mitsuhiro Arita', '1999', '5.09', '42347956010'),
]
rows = []
for stem, title, price, name, num, st, rar, ctype, fin, char, yr in OP:
    r = dict(base); r.update({HDR[0]: 'Add', 'StoreCategory': '42347759010', 'Title': title, 'StartPrice': price,
        'PicURL': f'{URL}{stem}-a12-front.jpg|{URL}{stem}-a12-back.jpg',
        'Description': f'<p>{name} {num} {rar} ({fin.lower()}) from the One Piece Card Game set {st}, English, Bandai. Condition: Near Mint, pack fresh. '
                       f'The photos are high-resolution scans of the exact card you will receive, front and back. Ships in a penny sleeve and toploader.</p>{BOX}',
        'ShippingProfileName': 'Under $20 - Free Shipping', 'C:Game': 'One Piece Card Game', 'C:Card Type': ctype, 'C:Manufacturer': 'Bandai',
        'C:Franchise': 'One Piece', 'C:Country of Origin': 'Japan', 'C:Vintage': 'No', 'C:Finish': fin, 'C:Card Name': name, 'C:Character': char,
        'C:Card Number': num, 'C:Set': st, 'C:Rarity': rar, 'C:Year Manufactured': yr})
    rows.append(r)
for stem, name, char, num, st, rar, stage, hp, typ, ill, yr, price, cat in PK:
    title = f"{name} {num} {rar} {st} Unlimited {yr} Pokemon TCG Vintage WOTC NM"
    if len(title) > 80: title = title.replace(' Pokemon TCG ', ' Pokemon ')
    if len(title) > 80: title = title.replace(' Vintage WOTC ', ' WOTC ')
    r = dict(base); r.update({HDR[0]: 'Add', 'StoreCategory': cat, 'Title': title, 'StartPrice': price,
        'PicURL': f'{URL}{stem}-a12-front.jpg|{URL}{stem}-a12-back.jpg',
        'Description': f'<p>{name} {num} {rar} from the {yr} Pokemon {st} set (Unlimited, non-holo), English, Wizards of the Coast. Condition: Near Mint. '
                       f'The photos are high-resolution scans of the exact card you will receive (front and back), not stock images. Ships in a penny sleeve and toploader.</p>{BOX}',
        'ShippingProfileName': 'Under $20 - Free Shipping', 'C:Game': 'Pokémon TCG', 'C:Card Type': 'Pokémon', 'C:Manufacturer': 'Wizards of the Coast',
        'C:Franchise': 'Pokémon', 'C:Country of Origin': 'United States', 'C:Vintage': 'Yes', 'C:Finish': 'Non-Holo', 'C:Card Name': name, 'C:Character': char,
        'C:Card Number': num, 'C:Set': st, 'C:Rarity': rar, 'C:Stage': stage, 'C:HP': hp, 'C:Type': typ, 'C:Illustrator': ill, 'C:Year Manufactured': yr})
    rows.append(r)
for r in rows:
    assert len(r['Title']) <= 80, (len(r['Title']), r['Title'])
    p = r['StartPrice']; assert float(p) >= 1.79 and p.endswith('9') and float(p) < 20
    print(p, len(r['Title']), r['Title'])
with open('uploads/a12-dec15-add.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=HDR, extrasaction='raise'); w.writeheader()
    for r in rows: w.writerow({k: r.get(k, '') for k in HDR})
with open('uploads/a12-dec15-qty.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['Action(SiteID=US|Country=US|Currency=USD|Version=1193|CC=UTF-8)', 'ItemID', 'CustomLabel', 'Quantity'])
    w.writerow(['Revise', '920143975650', 'D3 A12', '2']); w.writerow(['Revise', '920169898384', 'B7 A12', '2'])
