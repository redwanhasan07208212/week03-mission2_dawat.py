groom_side = ["Rahim Chaca", "Karim Mama", "Sumi Khala", "Jamil Bhai", "Rahim Chaca", "Nasir Sir"]
bride_side = ["Sumi Khala", "Nasir Sir", "Rubi Apa", "Tanvir", "Rubi Apa"]
friends_side = ["Tanvir", "Sakib", "Jamil Bhai"]  # bonus
hall = ("Shapla Community Center", 25)
per_plate = 350


def find_duplicates(lst):
    """Return a set of names that appear more than once in the list."""
    return {name for name in lst if lst.count(name) > 1}


def clean(lst):
    """Return a sorted list with duplicates removed."""
    return sorted(set(lst))


def both_sides_relatives(groom, bride):
    """Return the set of names present in both lists."""
    return set(groom) & set(bride)


def groom_only(groom, bride):
    """Return the set of names only in the groom's list."""
    return set(groom) - set(bride)


def bride_only(groom, bride):
    """Return the set of names only in the bride's list."""
    return set(bride) - set(groom)


def total_cards(groom, bride):
    """Return how many unique cards are needed for both sides."""
    return len(set(groom) | set(bride))


def total_guests(cards, per_card=4):
    """Return the expected number of guests."""
    return cards * per_card


def capacity_message(guests, hall_name, capacity):
    """Return a message about extra guests or empty seats."""
    if guests > capacity:
        return f"{guests - capacity} guests too many for {hall_name} ⚠️"
    return f"{capacity - guests} seats will remain empty"


def food_cost(guests, price_per_plate):
    """Return the total food cost."""
    return guests * price_per_plate


def all_guests(*lists):
    """Bonus: return the union of any number of lists."""
    result = set()
    for lst in lists:
        result |= set(lst)
    return result


# ----- Tests -----
groom_clean = clean(groom_side)
bride_clean = clean(bride_side)

print("Groom's duplicates →", find_duplicates(groom_side))
print("Bride's duplicates →", find_duplicates(bride_side))

cards = total_cards(groom_clean, bride_clean)
print("Total cards needed →", cards)
print("Both sides' relatives →", ", ".join(sorted(both_sides_relatives(groom_clean, bride_clean))))
print("Groom only →", ", ".join(sorted(groom_only(groom_clean, bride_clean))))
print("Bride only →", ", ".join(sorted(bride_only(groom_clean, bride_clean))))

hall_name, capacity = hall  # tuple unpacking

for per_card in (4, 3):
    guests = total_guests(cards, per_card)
    print(f"\nper_card={per_card}")
    print("Total guests →", guests)
    print(capacity_message(guests, hall_name, capacity))
    print(f"Food cost → ৳{food_cost(guests, per_plate):,}")

# hall[1] = 30
# This raises: TypeError: 'tuple' object does not support item assignment
# Tuples are immutable: we can't change their items after creation.
# That's why the hall info (which should not change) is stored in a tuple.

# Bonus
print("\nTotal cards with friends →", len(all_guests(groom_side, bride_side, friends_side)))