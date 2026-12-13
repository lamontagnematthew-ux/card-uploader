import csv
RAW = "https://raw.githubusercontent.com/lamontagnematthew-ux/card-uploader/main/photos/"
HDR = ["Action(SiteID=US|Country=US|Currency=USD|Version=1193|CC=UTF-8)", "CustomLabel", "Category", "StoreCategory", "Title", "StartPrice", "Quantity", "PicURL", "ConditionID", "CD:Card Condition - (ID: 40001)", "Description", "Format", "Duration", "Location", "PostalCode", "ShippingProfileName", "ReturnProfileName", "PaymentProfileName", "BestOfferEnabled", "PackageLength", "PackageWidth", "PackageDepth", "WeightMajor", "WeightMinor", "C:Game", "C:Card Type", "C:Language", "C:Manufacturer", "C:Franchise", "C:Card Size", "C:Material", "C:Age Level", "C:Autographed", "C:Customized", "C:Vintage", "C:Graded", "C:Country of Origin", "C:Finish", "C:Card Name", "C:Character", "C:Card Number", "C:Set", "C:Rarity", "C:Stage", "C:HP", "C:Type", "C:Illustrator", "C:Year Manufactured"]
CAT = {"Base Set": "42347956010", "Jungle": "42347957010", "Base Set 2": "42347959010", "Team Rocket": "42347960010", "Neo Discovery": "42347960010", "Gym Heroes": "42347960010"}
BOX = ('<div style="border:2px solid #1e4fa3;background:#eef3fc;padding:12px;margin-top:14px;font-family:Arial">'
       '<b>Bundle and save</b><br>Buy 3 or more cards under $5 and get 10% off automatically at checkout.<br>'
       'Every card under $20 ships free, and they all ship together in one envelope.<br>'
       '<a href="https://www.ebay.com/str/cardsbymatthew">Shop the rest of my store: cards_by_matthew</a></div>')
# group, file stem, name, character, number, set, rarity, stage, hp, type, illustrator, year, price, card type, title suffix
CARDS = [
 ("A3", "koffing-58-82-team-rocket", "Koffing", "Koffing", "58/82", "Team Rocket", "Common", "Basic", "40", "Grass", "Sumiyoshi Kizuki", "2000", "1.79", "Pokémon", ""),
 ("A3", "bellsprout-49-64-jungle", "Bellsprout", "Bellsprout", "49/64", "Jungle", "Common", "Basic", "40", "Grass", "Kagemaru Himeno", "1999", "1.79", "Pokémon", ""),
 ("A3", "weedle-70-75-neo-discovery", "Weedle", "Weedle", "70/75", "Neo Discovery", "Common", "Basic", "40", "Grass", "Miki Tanaka", "2001", "1.79", "Pokémon", ""),
 ("A3", "dark-vaporeon-45-82-team-rocket", "Dark Vaporeon", "Vaporeon", "45/82", "Team Rocket", "Uncommon", "Stage 1", "60", "Water", "Mitsuhiro Arita", "2000", "8.29", "Pokémon", ""),
 ("A3", "abra-43-102-base-set", "Abra", "Abra", "43/102", "Base Set", "Common", "Basic", "30", "Psychic", "Mitsuhiro Arita", "1999", "1.79", "Pokémon", " Card"),
 ("A3", "oddish-58-64-jungle", "Oddish", "Oddish", "58/64", "Jungle", "Common", "Basic", "50", "Grass", "Keiji Kinebuchi", "1999", "1.79", "Pokémon", ""),
 ("A3", "imposter-oaks-revenge-76-82-team-rocket", "Imposter Oak's Revenge", "Professor Oak", "76/82", "Team Rocket", "Uncommon", "", "", "", "Ken Sugimori", "2000", "3.99", "Trainer", ""),
 ("A3", "tyrogue-66-75-neo-discovery", "Tyrogue", "Tyrogue", "66/75", "Neo Discovery", "Common", "Basic", "30", "Fighting", "Miki Tanaka", "2001", "1.79", "Pokémon", ""),
 ("A3", "haunter-29-102-base-set", "Haunter", "Haunter", "29/102", "Base Set", "Uncommon", "Stage 1", "60", "Psychic", "Keiji Kinebuchi", "1999", "1.79", "Pokémon", ""),
 ("A4", "spinarak-64-75-neo-discovery", "Spinarak", "Spinarak", "64/75", "Neo Discovery", "Common", "Basic", "50", "Grass", "Yukiko Baba", "2001", "1.79", "Pokémon", ""),
 ("A4", "seel-61-130-base-set-2", "Seel", "Seel", "61/130", "Base Set 2", "Uncommon", "Basic", "60", "Water", "Ken Sugimori", "2000", "1.79", "Pokémon", ""),
 ("A4", "squirtle-93-130-base-set-2", "Squirtle", "Squirtle", "93/130", "Base Set 2", "Common", "Basic", "40", "Water", "Mitsuhiro Arita", "2000", "1.79", "Pokémon", ""),
 ("A4", "wartortle-63-130-base-set-2", "Wartortle", "Wartortle", "63/130", "Base Set 2", "Uncommon", "Stage 1", "70", "Water", "Ken Sugimori", "2000", "1.79", "Pokémon", ""),
 ("A4", "mistys-starmie-56-132-gym-heroes", "Misty's Starmie", "Starmie", "56/132", "Gym Heroes", "Uncommon", "Stage 1", "80", "Water", "Ken Sugimori", "2000", "4.29", "Pokémon", ""),
 ("A4", "machop-52-102-base-set", "Machop", "Machop", "52/102", "Base Set", "Common", "Basic", "50", "Fighting", "Mitsuhiro Arita", "1999", "1.79", "Pokémon", ""),
 ("A4", "starmie-94-130-base-set-2", "Starmie", "Starmie", "94/130", "Base Set 2", "Common", "Stage 1", "60", "Water", "Keiji Kinebuchi", "2000", "1.79", "Pokémon", ""),
 ("A4", "weepinbell-48-64-jungle", "Weepinbell", "Weepinbell", "48/64", "Jungle", "Uncommon", "Stage 1", "70", "Grass", "Kagemaru Himeno", "1999", "1.79", "Pokémon", ""),
 ("A4", "pineco-61-75-neo-discovery", "Pineco", "Pineco", "61/75", "Neo Discovery", "Common", "Basic", "40", "Grass", "Tomokazu Komiya", "2001", "1.79", "Pokémon", ""),
]
rows = []
for g, stem, name, char, num, st, rar, stage, hp, typ, ill, yr, price, ctype, suf in CARDS:
    title = f"{name} {num} {rar} {st} Unlimited {yr} Pokemon TCG Vintage WOTC NM{suf}"
    if len(title) > 80: title = title.replace(" Pokemon TCG ", " Pokemon ")
    if len(title) > 80: title = title.replace(" Vintage WOTC ", " WOTC ")
    assert len(title) <= 80, title
    p = float(price); assert p >= 1.79 and price.endswith("9")
    folder = f"{g}D13"
    pics = f"{RAW}{folder}/{stem}-{g.lower()}-front.jpg|{RAW}{folder}/{stem}-{g.lower()}-back.jpg"
    desc = (f"<p>{name} {num} {rar} from the {yr} Pokemon {st} set (Unlimited, non-holo), English, Wizards of the Coast. "
            f"Condition: Near Mint. The photos are high-resolution scans of the exact card you will receive (front and back), not stock images. "
            f"Ships in a penny sleeve and toploader.</p>{BOX}")
    rows.append(["Add", g, "183454", CAT[st], title, price, "1", pics, "4000", "400010", desc, "FixedPrice", "GTC", "Saint Clair, MI", "48079",
                 "Under $20 - Free Shipping", "No Return Accepted (274946871012)", "eBay Managed Payments (274946873012) Copy", "0", "11", "6", "1", "0", "1",
                 "Pokémon TCG", ctype, "English", "Wizards of the Coast", "Pokémon", "Standard", "Card Stock", "6+", "No", "No", "Yes", "No", "United States",
                 "Non-Holo", name, char, num, st, rar, stage, hp, typ, ill, yr])
    print(f"{g} ${price:>5} {title}")
with open("uploads/a3-a4-vintage-dec13-add.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(HDR); w.writerows(rows)
