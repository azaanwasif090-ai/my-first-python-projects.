print("=========================================")
print("   WELCOME TO THE HOGWARTS EXPERIENCE    ")
print("=========================================")

# --- PART 1: THE SORTING HAT ---
def get_house():
    print("\n--- PART 1: THE SORTING HAT ---")
    g, r, h, s = 0, 0, 0, 0

    print("\n1. A friend is stuck on a tough project. What do you do?")
    ans = input("a) Jump in and defend them  b) Research the answer  c) Help everyone stay calm  d) Take charge and lead: ").lower()
    if ans == "a": g += 1
    elif ans == "b": r += 1
    elif ans == "c": h += 1
    elif ans == "d": s += 1

    print("\n2. Which class sounds most exciting?")
    ans = input("a) Defense Against the Dark Arts  b) Charms & Spells  c) Herbology  d) Potions: ").lower()
    if ans == "a": g += 1
    elif ans == "b": r += 1
    elif ans == "c": h += 1
    elif ans == "d": s += 1

    print("\n3. What matters most to you?")
    ans = input("a) Courage  b) Wisdom  c) Loyalty  d) Ambition: ").lower()
    if ans == "a": g += 1
    elif ans == "b": r += 1
    elif ans == "c": h += 1
    elif ans == "d": s += 1

    print("\n4. Pick a place to explore:")
    ans = input("a) Forbidden Forest  b) Ancient Library  c) Cozy Kitchens  d) Secret Dungeons: ").lower()
    if ans == "a": g += 1
    elif ans == "b": r += 1
    elif ans == "c": h += 1
    elif ans == "d": s += 1

    print("\n5. How do you handle a big challenge?")
    ans = input("a) Face it head-on  b) Outsmart it  c) Team up with friends  d) Find the smartest shortcut: ").lower()
    if ans == "a": g += 1
    elif ans == "b": r += 1
    elif ans == "c": h += 1
    elif ans == "d": s += 1

    # Find the highest score
    scores = {"Gryffindor": g, "Ravenclaw": r, "Hufflepuff": h, "Slytherin": s}
    house = max(scores, key=scores.get)
    print(f"\n>>> The Sorting Hat shouts: {house.upper()}! <<<")
    return house


# --- PART 2: OLLIVANDERS WAND SHOP ---
def get_wand():
    print("\n--- PART 2: OLLIVANDERS WAND SHOP ---")
    phoenix, dragon, unicorn = 0, 0, 0

    print("\n1. Pick a time of day:")
    ans = input("a) Sunrise  b) Midnight  c) Golden Afternoon: ").lower()
    if ans == "a": phoenix += 1
    elif ans == "b": dragon += 1
    elif ans == "c": unicorn += 1

    print("\n2. What is your greatest strength?")
    ans = input("a) Rising back up after failing  b) Pure power and focus  c) Kindness and consistency: ").lower()
    if ans == "a": phoenix += 1
    elif ans == "b": dragon += 1
    elif ans == "c": unicorn += 1

    print("\n3. Pick an element:")
    ans = input("a) Fire  b) Lightning  c) Earth: ").lower()
    if ans == "a": phoenix += 1
    elif ans == "b": dragon += 1
    elif ans == "c": unicorn += 1

    print("\n4. Choose a gemstone:")
    ans = input("a) Ruby  b) Emerald  c) Pearl: ").lower()
    if ans == "a": phoenix += 1
    elif ans == "b": dragon += 1
    elif ans == "c": unicorn += 1

    print("\n5. What kind of magic would you master first?")
    ans = input("a) Healing & rebirth spells  b) Powerful dueling spells  c) Protective charms: ").lower()
    if ans == "a": phoenix += 1
    elif ans == "b": dragon += 1
    elif ans == "c": unicorn += 1

    cores = {
        "Elder wood with a Phoenix Feather core": phoenix,
        "Ebony wood with a Dragon Heartstring core": dragon,
        "Willow wood with a Unicorn Hair core": unicorn
    }
    wand = max(cores, key=cores.get)
    print(f"\n>>> A wand chooses you: {wand}! <<<")
    return wand


# --- PART 3: THE PATRONUS CHARM ---
def get_patronus():
    print("\n--- PART 3: EXPECTO PATRONUM ---")
    stag, owl, wolf = 0, 0, 0

    print("\n1. Where do you feel most peaceful?")
    ans = input("a) Deep in a quiet forest  b) High up looking at the stars  c) Running with a close group: ").lower()
    if ans == "a": stag += 1
    elif ans == "b": owl += 1
    elif ans == "c": wolf += 1

    print("\n2. How do your friends describe you?")
    ans = input("a) Protective  b) Observant  c) Loyal: ").lower()
    if ans == "a": stag += 1
    elif ans == "b": owl += 1
    elif ans == "c": wolf += 1

    print("\n3. Pick a season:")
    ans = input("a) Autumn  b) Winter  c) Spring: ").lower()
    if ans == "a": stag += 1
    elif ans == "b": owl += 1
    elif ans == "c": wolf += 1

    print("\n4. What motivates you most?")
    ans = input("a) Protecting people I care about  b) Discovering hidden truths  c) Never leaving anyone behind: ").lower()
    if ans == "a": stag += 1
    elif ans == "b": owl += 1
    elif ans == "c": wolf += 1

    print("\n5. Choose a superpower:")
    ans = input("a) Super speed  b) Flight  c) Enhanced senses: ").lower()
    if ans == "a": stag += 1
    elif ans == "b": owl += 1
    elif ans == "c": wolf += 1

    animals = {"Stag": stag, "Snowy Owl": owl, "Timber Wolf": wolf}
    patronus = max(animals, key=animals.get)
    print(f"\n>>> Silver mist bursts from your wand... Your Patronus is a {patronus.upper()}! <<<")
    return patronus


# --- RUN THE FULL EXPERIENCE ---
my_house = get_house()
my_wand = get_wand()
my_patronus = get_patronus()

print("\n=========================================")
print("         YOUR WIZARDING PROFILE          ")
print("=========================================")
print("House:    ", my_house)
print("Wand:     ", my_wand)
print("Patronus: ", my_patronus)
print("=========================================")
