import time

def pause(seconds=1.6):
    time.sleep(seconds)

def title_banner():
    print("==========================================================")
    print("        THE SERPENT'S ASTROLABE: A HOGWARTS NOVEL         ")
    print("==========================================================\n")
    pause(1)

def get_valid_choice(prompt, valid_options):
    while True:
        choice = input(prompt).lower().strip()
        if choice in valid_options:
            return choice
        print(f"Invalid choice! Please type one of: {', '.join(valid_options)}")

def play_hogwarts_novel():
    title_banner()
    name = input("Enter your wizard/witch name: ").strip()
    if not name:
        name = "Avery"

    # Player Profile & Story Stats
    house = "Slytherin"
    wand = "13-inch Hazel wood wand with a Dragon Heartstring core, hard flexibility"
    patronus = "Bay Mare"
    dueling_skill = 0
    mystery_clues = 0
    loyalty_points = 0

    print(f"\nProfile Loaded: {name} | House: {house}")
    print(f"Wand: {wand}")
    print(f"Patronus: {patronus}\n")
    pause(1.5)

    # ==========================================
    # CHAPTER 1: THE DUNGEON COMMON ROOM
    # ==========================================
    print("CHAPTER 1: WHISPERS BENEATH THE BLACK LAKE")
    print("-" * 45)
    pause(1)
    print(f"Green light from the Black Lake rippled across the stone walls of the {house} common room.")
    pause(1.6)
    print(f"{name} sat near the crackling fireplace, turning a {wand} between restless fingers.")
    pause(1.6)
    print("Hazel wands were famous for reacting to their owner's deepest emotions—and tonight, the tip gave off tiny silver sparks.")
    pause(1.6)
    print("A folded parchment slid under the heavy stone door. On it was a silver serpent crest and three words:")
    pause(1.4)
    print("'MIDNIGHT. RESTRICTED SECTION.'")
    pause(1.6)

    c1 = get_valid_choice(
        "\nHow do you respond?\n"
        "a) Head straight to the library alone to investigate before anyone else arrives\n"
        "b) Wake your sharpest Slytherin classmate so you have backup\n"
        "c) Study the parchment with a revealing charm first to check for traps: ",
        ["a", "b", "c"]
    )

    if c1 == "a":
        dueling_skill += 1
        print("\nYou slip out silently through the dungeon corridors, relying on your own instincts.")
    elif c1 == "b":
        loyalty_points += 1
        print("\nYou wake your trusted dorm-mate, Cassian. Two Slytherin minds are always sharper than one.")
    else:
        mystery_clues += 1
        print("\nYou tap the parchment with your Hazel wand. Hidden ink glows: 'Beware the Shadow Sentinels.'")
    pause(1.8)

    # ==========================================
    # CHAPTER 2: THE RESTRICTED SECTION
    # ==========================================
    print("\nCHAPTER 2: SHADOWS IN THE LIBRARY")
    print("-" * 45)
    pause(1)
    print("High shelves towered like dark cliffs inside the Restricted Section.")
    pause(1.6)
    print("In the center aisle stood a floating brass sphere—Salazar Slytherin's lost Astrolabe, humming with ancient magic.")
    pause(1.6)
    if c1 == "b":
        print("Cassian kept watch near the archway while you stepped closer to examine the spinning rings.")
    else:
        print("Moonlight spilled through the tall gothic windows as you stepped closer to the spinning rings.")
    pause(1.6)
    print("Suddenly, the temperature plunged. Frost crawled across the floorboards, and a shadowy Dementor-like wraith glided out from behind the bookshelves!")
    pause(1.8)

    c2 = get_valid_choice(
        "\nThe cold closes in. What do you do?\n"
        "a) Raise your Hazel wand and summon your Patronus immediately\n"
        "b) Grab the Astrolabe first and blast a defensive shield charm\n"
        "c) Use the shelves to outmaneuver the wraith and lure it toward the moonlight: ",
        ["a", "b", "c"]
    )

    if c2 == "a":
        dueling_skill += 1
        print(f"\nYou focus on your strongest memory and shout: 'EXPECTO PATRONUM!'")
        pause(1.4)
        print(f"A brilliant silver {patronus} bursts from your {wand}, galloping forward with thunderous grace and driving the shadow back!")
    elif c2 == "b":
        mystery_clues += 1
        print("\nYour Dragon Heartstring core roars to life with a blazing golden shield, giving you just enough time to snatch the Astrolabe!")
    else:
        mystery_clues += 1
        dueling_skill += 1
        print("\nWith classic Slytherin strategy, you weave between the towering bookcases, trapping the wraith in a beam of pure moonlight.")
    pause(1.8)

    # ==========================================
    # CHAPTER 3: THE CHAMBER OF TRIALS
    # ==========================================
    print("\nCHAPTER 3: THE SECRET PASSAGE")
    print("-" * 45)
    pause(1)
    print("Behind the shelf where the wraith vanished, a stone archway swung open, revealing stairs descending deep beneath Hogwarts.")
    pause(1.6)
    print("At the bottom lay an underground lake lit by floating emerald lanterns, and a locked obsidian gate.")
    pause(1.6)
    if mystery_clues >= 1:
        print("Because you uncovered extra clues earlier, you notice ancient runes carved into the gate: 'Only true ambition tempered by wisdom may pass.'")
        pause(1.6)

    c3 = get_valid_choice(
        "\nHow do you open the obsidian gate?\n"
        "a) Channel pure Dragon Heartstring power into a breaking spell\n"
        "b) Trace the serpent runes gently with the tip of your Hazel wand\n"
        "c) Align the rings of the brass Astrolabe with the stars reflected in the water: ",
        ["a", "b", "c"]
    )

    if c3 == "a":
        dueling_skill += 1
        print("\nSparks erupt like lightning! Your hard-flexibility wand forces the ancient lock open through sheer magical strength.")
    elif c3 == "b":
        loyalty_points += 1
        print("\nYour Hazel wand resonates with the gate's magic, and the stone doors glide open without a sound.")
    else:
        mystery_clues += 2
        print("\nClick! The Astrolabe locks into alignment, revealing a hidden vault untouched for a thousand years.")
    pause(1.8)

    # ==========================================
    # CHAPTER 4: THE FINAL REVELATION & ENDINGS
    # ==========================================
    print("\nCHAPTER 4: LEGACY OF THE SERPENT")
    print("-" * 45)
    pause(1)
    print("Inside the vault stood a podium holding an ancient spellbook—and a mirror showing the future of Hogwarts.")
    pause(1.6)
    print(f"Your {patronus} reappeared beside you in silver mist, standing guard as the Astrolabe settled into your hands.")
    pause(1.8)

    # Determine Ending based on player's accumulated choices
    if mystery_clues >= 3:
        print("\n>>> ENDING 1: THE ARCH-SCHOLAR OF SLYTHERIN <<<")
        print(f"By solving every riddle and unlocking the Astrolabe's true secret, {name} uncovered lost magic that will protect Hogwarts for centuries.")
        print("Even the Headmaster admitted no Slytherin had shown such brilliance in generations.")
    elif dueling_skill >= 3:
        print("\n>>> ENDING 2: CHAMPION OF THE DRAGON CORE <<<")
        print(f"Wielding a 13-inch Hazel wand with unmatched power, {name} defeated every guardian in the depths.")
        print("Word of your fearless skill spread across every house—earning 150 points for Slytherin!")
    elif loyalty_points >= 2:
        print("\n>>> ENDING 3: THE STRATEGIC LEADER <<<")
        print(f"True leadership isn't walking alone. With loyal allies at your side and your {patronus} lighting the way, {name} secured the vault safely.")
        print("Your name was etched onto the Slytherin Honor Roll as a future leader of the wizarding world.")
    else:
        print("\n>>> ENDING 4: KEEPER OF THE HIDDEN PATH <<<")
        print(f"{name} returned to the Slytherin dungeons just before dawn, the brass Astrolabe safely hidden.")
        print("Some secrets are meant to be guarded quietly—and your real adventure at Hogwarts has only just begun.")

    print("\n==========================================================")
    print(f"FINAL STATS | Dueling: {dueling_skill} | Clues: {mystery_clues} | Leadership: {loyalty_points}")
    print("==========================================================")

# --- REPLAY LOOP ---
while True:
    play_hogwarts_novel()
    again = get_valid_choice("\nWould you like to play again and try different choices for a new ending? (yes/no): ", ["yes", "no"])
    if again == "no":
        print("\nMischief Managed! Save this file to your GitHub repository as hogwarts_novel.py!")
        break
