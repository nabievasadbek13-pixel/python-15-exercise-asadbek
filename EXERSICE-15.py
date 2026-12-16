# BUS CARD --- 1
balance = 20000
fare = 3400
trips = ["home-university", "university-bazaar", "bazaar-gym", "gym-home"]

done = 0
for trip in trips:
    if balance < fare:
        print(f"Warning: not enough balance for {trip} (balance {balance}, fare {fare}). Stopping.")
        break
    balance -= fare
    done += 1
    print(f"{trip}: -{fare}, balance {balance}")

print(f"End of day. Trips: {done}, spent: {done * fare} so'm")


# EXAM RESULTS --- 2
scores = [78, 45, 92, 61, 38, 85]
fail = 0
succeed = 0
highest = 0
total = 0

for i in scores:
    if i >= 60:
        succeed += 1
    else:
        fail += 1

    if i > highest:
        highest = i

    total += i          # fixed: now inside the loop

average = total / len(scores)

print(scores)
print("Pass:", succeed)
print("Fail:", fail)
print("Highest:", highest)
print("Average:", round(average))


# BAZAAR SHOPPING LIST --- 3
products = ["tomatoes", "beef", "rice", "bread", "apples"]
prices = [12000, 95000, 18000, 4000, 15000]
under_20000 = []
total = sum(prices)
most_expensive = products[prices.index(max(prices))]

for product, price in zip(products, prices):
    print(f"{product} - {price}")
    if price < 20000:
        under_20000.append(product)     # fixed

print(f"Total: {total}")
print(f"Most expensive: {most_expensive}")   # fixed: after the loop
print("Under 20000: " + ", ".join(under_20000))


# PASSWORD INSPECTOR --- 4
passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]

for p in passwords:
    if len(p) < 8:
        print(p, "-> WEAK (shorter than 8)")
    elif not any(c.isdigit() for c in p):
        print(p, "-> WEAK (no digit)")
    elif not any(c.isupper() for c in p):
        print(p, "-> WEAK (no uppercase letter)")
    else:
        print(p, "-> STRONG")


# WEATHER WEEK --- 5
temps = [-2, 1, 4, 3, -1, 0, 5]

warmest_day = temps.index(max(temps)) + 1
coldest_day = temps.index(min(temps)) + 1
below_zero = len([t for t in temps if t < 0])
above_zero = [t for t in temps if t > 0]

print(f"Warmest: day {warmest_day} ({max(temps)}°C), Coldest: day {coldest_day} ({min(temps)}°C)")
print("Days below zero:", below_zero)
print("Above zero:", above_zero)


# PHONE BOOK --- 6
contacts = {"Aziz": "+998901112233", "Malika": "+998935554411"}

def add_contact(name, number):
    contacts[name] = number
    print("Added:", name)

def find_contact(name):
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:                                  # fixed: lines up with if
        print(f"{name}: Not found")

def show_all():
    print(f"--- All contacts ({len(contacts)}) ---")
    for name, number in contacts.items():
        print(f"{name}: {number}")

add_contact("Dilshod", "+998977778899")
find_contact("Malika")
find_contact("Javlon")
show_all()


# CURRENCY EXCHANGE DESK --- 7
def convert(amount_usd, rate):
    return amount_usd * rate

def convert_back(amount_uzs, rate):
    return amount_uzs / rate

customers = [("Umid", 100), ("Sevara", 250), ("Botir", 40)]
rate = 12650

for name, usd in customers:
    print(f"{name}: {usd} USD = {convert(usd, rate)} so'm")

# Bonus
print(f"1265000 so'm = {convert_back(1265000, rate)} USD")

#Vocabulary trainer
words = {"olma": "apple", "kitob": "book", "quyosh": "sun", "daryo": "river"}
answers = {"olma": "apple", "kitob": "notebook", "quyosh": "sun", "daryo": "sea"}

score = 0

for uzbek, correct in words.items():
    given = answers[uzbek]
    if given == correct:
        print(f"{uzbek} -> {given} ✓")
        score += 1
    else:
        print(f"{uzbek} -> {given} ✗ (correct: {correct})")

percent = score / len(words) * 100
print(f"Score: {score}/{len(words)} ({percent:.0f}%)")


# CAFÉ ORDER --- 9
menu = {"osh": 35000, "lagman": 32000, "somsa": 8000, "choy": 3000, "kola": 10000}
order = {"osh": 2, "somsa": 4, "choy": 3}

def bill(menu, order):
    subtotal = 0
    for item, qty in order.items():
        if item not in menu:
            print(f"Sorry, '{item}' is not on the menu. Skipped.")
            continue
        line = menu[item] * qty
        subtotal += line
        print(f"{item} x{qty} = {line}")

    service = round(subtotal * 0.10)
    total = subtotal + service

    print(f"Subtotal: {subtotal}")
    print(f"Service 10%: {service}")
    print(f"TOTAL: {total} so'm")

bill(menu, order)                          # fixed: now actually called
#
#ATTENDANCE CHECK
attendance = {
    "Aziza": [1, 1, 0, 1, 1],
    "Bekzod": [1, 0, 0, 1, 0],
    "Kamola": [1, 1, 1, 1, 1],
}

perfect = []

for name, days in attendance.items():
    percent = sum(days) / len(days) * 100
    flag = "WARNING" if percent < 80 else ""
    print(f"{name}: {percent:.0f}% {flag}")

    if 0 not in days:
        perfect.append(name)

print("Perfect attendance:", ", ".join(perfect))

#TEXT ANALYZER 11
def analyze(text):
    words = text.lower().split()

    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1

    longest = max(words, key=len)

    print("Words:", len(words))
    print("Longest word:", longest)
    print("Counts:", counts)

analyze("Bu yil qish sovuq keldi lekin bu yil qor kam")

#TAXI FARE CALC12
def fare(km, minutes, is_night):
    price = 5000 + 2000 * km + 300 * minutes
    if is_night:
        price *= 1.5
    return int(price / 100 + 0.5) * 100

rides = [(7, 18, False), (12, 25, True), (3, 9, False)]

for number, (km, minutes, is_night) in enumerate(rides, start=1):
    when = "night" if is_night else "day"
    print(f"Ride {number}: {km} km, {minutes} min, {when} -> {fare(km, minutes, is_night)} so'm")

###FOOTBAL COMPETETION13
results = [
    ("Paxtakor", "Navbahor", 2, 1),
    ("Bunyodkor", "Paxtakor", 0, 0),
    ("Navbahor", "Bunyodkor", 3, 2),
]

points = {}

for home, away, home_goals, away_goals in results:
    points.setdefault(home, 0)
    points.setdefault(away, 0)

    if home_goals > away_goals:
        points[home] += 3
    elif home_goals < away_goals:
        points[away] += 3
    else:
        points[home] += 1
        points[away] += 1

table = sorted(points.items(), key=lambda item: item[1], reverse=True)

for place, (team, pts) in enumerate(table, start=1):
    word = "pt" if pts == 1 else "pts"
    print(f"{place}. {team} - {pts} {word}")
 #QUIZ GAME ENGINE 14
questions = [
    {"q": "Capital of Uzbekistan?", "options": ["Samarkand", "Tashkent", "Bukhara"], "correct": 1},
    {"q": "2 + 2 * 2 = ?", "options": ["6", "8", "4"], "correct": 0},
    {"q": "Largest planet?", "options": ["Mars", "Saturn", "Jupiter"], "correct": 2},
    {"q": "Year Amir Temur was born?", "options": ["1336", "1405", "1250"], "correct": 0},
]

answers = [1, 1, 2, 0]  # the player's chosen option indexes


def play(questions, answers):
    score = 0

    for number, (item, chosen) in enumerate(zip(questions, answers), start=1):
        given = item["options"][chosen]
        correct = item["options"][item["correct"]]

        if chosen == item["correct"]:
            print(f"Q{number}: {item['q']} -> {given} ✓")
            score += 1
        else:
            print(f"Q{number}: {item['q']} -> {given} ✗ (correct: {correct})")

    percent = score / len(questions) * 100

    if percent == 100:
        verdict = "Champion!"
    elif percent >= 50:
        verdict = "Not bad"
    else:
        verdict = "Read more books"

    print(f"Result: {score}/{len(questions)} ({percent:.0f}%) - {verdict}")


play(questions, answers)
#SHOP INVERTORY MANAGER 15

stock = {
    "cola": {"price": 10000, "qty": 24},
    "pepsi": {"price": 9500, "qty": 0},
    "suv": {"price": 2000, "qty": 150},
}

def sell(name, qty):
    if name not in stock:
        print(f"Cannot sell {name} - not in the shop")
    elif stock[name]["qty"] < qty:
        print(f"Cannot sell {qty} {name} - only {stock[name]['qty']} left")
    else:
        stock[name]["qty"] -= qty
        print(f"Sold {qty} {name}")

def restock(name, qty):
    if name not in stock:
        print(f"Cannot restock {name} - not in the shop")
    else:
        stock[name]["qty"] += qty
        print(f"Restocked {name} +{qty}")

def report():
    print("--- INVENTORY ---")
    total = 0
    for name, item in stock.items():
        value = item["price"] * item["qty"]
        total += value
        flag = " OUT OF STOCK" if item["qty"] == 0 else ""
        print(f"{name}: {item['qty']} pcs x {item['price']} = {value}{flag}")
    print(f"Total value: {total} so'm")

sell("cola", 2)
sell("pepsi", 5)
restock("pepsi", 12)
report()
