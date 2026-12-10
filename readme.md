# 💌 Wedding Dawat List Manager (Python)

A Python program that merges the groom's and bride's guest lists, removes duplicate names, and works out how many invitation cards to print. It also checks whether the guests fit in the hall and calculates the food cost, all using **sets** and **tuples**.

> Python Mission 2 of my course. Practices sets, set operations, tuples, tuple unpacking, and functions with default parameters and `*args`.

---

## 🎯 The Problem

Before a wedding, the groom's side and the bride's side each send a guest list. Some names appear twice in the same list, and some people are relatives of **both** families. Nobody should get two cards, so the program has to find out how many people are _actually_ invited.

---

## ✨ Features

- 🔍 **Finds duplicate names** inside a list
- 🧹 **Cleans a list**: removes duplicates and sorts the names
- 🤝 **Set operations** to find:
  - Total unique cards needed (union)
  - Relatives of both sides (intersection)
  - Groom-only and bride-only guests (difference)
- 👥 **Estimates guests** from the number of cards (default 4 guests per card)
- 🏛️ **Checks hall capacity**: shows how many guests are extra, or how many seats stay empty
- 🍽️ **Calculates food cost** at ৳350 per plate
- ⭐ **Bonus:** `all_guests(*lists)` merges any number of lists (for example, the friends' list)

---

## 📋 Data Used

```python
groom_side = ["Rahim Chaca", "Karim Mama", "Sumi Khala", "Jamil Bhai", "Rahim Chaca", "Nasir Sir"]
bride_side = ["Sumi Khala", "Nasir Sir", "Rubi Apa", "Tanvir", "Rubi Apa"]
hall = ("Shapla Community Center", 25)   # tuple: the hall info should not change
per_plate = 350                          # food cost per plate in taka
```

---

## 🧩 Functions

| Function                                        | What it does                          | Returns       |
| ----------------------------------------------- | ------------------------------------- | ------------- |
| `find_duplicates(lst)`                          | Finds names written more than once    | A set         |
| `clean(lst)`                                    | Removes duplicates and sorts          | A sorted list |
| `both_sides_relatives(groom, bride)`            | Names in both lists (`&`)             | A set         |
| `groom_only(groom, bride)`                      | Names only in the groom's list (`-`)  | A set         |
| `bride_only(groom, bride)`                      | Names only in the bride's list (`-`)  | A set         |
| `total_cards(groom, bride)`                     | Unique names across both lists (`\|`) | A number      |
| `total_guests(cards, per_card=4)`               | Expected guests                       | A number      |
| `capacity_message(guests, hall_name, capacity)` | Extra guests or empty seats           | A message     |
| `food_cost(guests, price_per_plate)`            | Total food cost                       | A number      |
| `all_guests(*lists)`                            | Union of any number of lists (bonus)  | A set         |

---

## 🚀 How to Run

**Requirements:** Python 3.6 or higher.

```bash
# 1. Clone the repository
git clone https://github.com/redwanhasan07208212/week03-mission2_dawat.py.git
cd week03-mission2_dawat.py

# 2. Run the program
python3 mission2_dawat.py
```

---

## 🧠 How It Works

The key idea is that a **set** never keeps duplicates, and sets support math-style operations:

| Operation    | Symbol | Question it answers                             |
| ------------ | :----: | ----------------------------------------------- |
| Union        |  `\|`  | Who is invited in total? (nobody counted twice) |
| Intersection |  `&`   | Who is a relative of both sides?                |
| Difference   |  `-`   | Who belongs to only one side?                   |

```python
set(groom) | set(bride)   # all unique guests  → 7 cards
set(groom) & set(bride)   # both sides          → Sumi Khala, Nasir Sir
set(groom) - set(bride)   # groom only          → Rahim Chaca, Karim Mama, Jamil Bhai
```

### Why is the hall a tuple?

```python
hall_name, capacity = hall   # tuple unpacking
```

Trying `hall[1] = 30` raises `TypeError: 'tuple' object does not support item assignment`. Tuples are **immutable**, so the hall name and capacity can't be changed by accident.

---

## 🧪 Test Cases

| Check                             | Expected                             |
| --------------------------------- | ------------------------------------ |
| Groom's duplicates                | `{'Rahim Chaca'}`                    |
| Bride's duplicates                | `{'Rubi Apa'}`                       |
| Total cards                       | 7                                    |
| Both sides' relatives             | Nasir Sir, Sumi Khala                |
| Groom only                        | Jamil Bhai, Karim Mama, Rahim Chaca  |
| Bride only                        | Rubi Apa, Tanvir                     |
| `per_card=4`                      | 28 guests, 3 guests too many, ৳9,800 |
| `per_card=3`                      | 21 guests, 4 seats empty, ৳7,350     |
| Bonus: three lists (with friends) | 8 cards                              |

---

## 🖥️ Sample Output

```
Groom's duplicates → {'Rahim Chaca'}
Bride's duplicates → {'Rubi Apa'}
Total cards needed → 7
Both sides' relatives → Nasir Sir, Sumi Khala
Groom only → Jamil Bhai, Karim Mama, Rahim Chaca
Bride only → Rubi Apa, Tanvir

per_card=4
Total guests → 28
3 guests too many for Shapla Community Center ⚠️
Food cost → ৳9,800

per_card=3
Total guests → 21
4 seats will remain empty
Food cost → ৳7,350

Total cards with friends → 8
```

---

## 📚 Concepts Practiced

- Sets and set operations (`|`, `&`, `-`)
- Removing duplicates with `set()`
- Tuples and **tuple unpacking**
- Tuple **immutability**
- Set comprehensions
- Default parameters (`per_card=4`) and `*args`
- Writing small, single-purpose functions with docstrings

---

## 🔮 Possible Improvements

- Read the guest lists from a text or CSV file
- Add a simple menu so a family member can use it without editing code
- Support different plate prices for adults and children
- Save the final invitation list to a file

---

## 👤 Author

**Redwan Hasan**
Frontend developer based in Dhaka, Bangladesh
[GitHub](https://github.com/redwanhasan07208212)
