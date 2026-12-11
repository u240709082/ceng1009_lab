# 1.
sentence = "THiS iS String with Upper and lower case Letters."
sentence = sentence.lower()

alphabet = "abcdefghijklmnopqrstuvwxyz"
counts = {}

for ch in sentence:
    if ch in alphabet:
        if ch in counts:
            counts[ch] = counts[ch] + 1
        else:
            counts[ch] = 1

keys = list(counts.keys())
keys.sort()

for k in keys:
    print(k, counts[k])


# 2.
def add_fruit(inventory, fruit, quantity=0):
    if fruit in inventory:
        inventory[fruit] = inventory[fruit] + quantity
    else:
        inventory[fruit] = quantity

new_inventory = {}
add_fruit(new_inventory, 'strawberries', 10)
print('strawberries' in new_inventory)
print(new_inventory['strawberries'])
add_fruit(new_inventory, 'strawberries', 25)
print(new_inventory['strawberries'])
add_fruit(new_inventory, 'bananas')
print(new_inventory['bananas'])


# 3.
def translator(sentence):
    pirate_dict = {
        "sir": "matey",
        "hotel": "fleabag inn",
        "student": "swabbie",
        "boy": "matey",
        "madam": "proud beauty",
        "professor": "foul blaggart",
        "hello": "avast",
        "students": "swabbies"
    }
    words = sentence.split()
    result = []
    for w in words:
        if w in pirate_dict:
            result.append(pirate_dict[w])
        else:
            result.append(w)
    return " ".join(result)


# 4.
grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
          "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}

# a)
def average(scores):
    total = 0
    for s in scores:
        total = total + s
    return total / len(scores)

# b)
def getGrade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"

def reportCard(grades):
    for name in grades:
        avg = average(grades[name])
        grade = getGrade(avg)
        print(name, round(avg, 1), grade)

# c)
def topStudent(grades):
    best_name = ""
    best_avg = -1
    for name in grades:
        avg = average(grades[name])
        if avg > best_avg:
            best_avg = avg
            best_name = name
    return best_name

# d)
# Output: [85, 92, 78, 100]
# Explanation: Lists inside the dictionary are mutable objects.
# ayse and grades["Ayşe"] reference the exact same list in memory (aliasing).
# When addScore appends 100 to the list in grades, ayse reflects that same change.


# 5.
# a)
def wordCount(text):
    words = text.lower().split()
    counts = {}
    for w in words:
        if w in counts:
            counts[w] = counts[w] + 1
        else:
            counts[w] = 1
    return counts

# b)
def mostCommon(counts):
    max_word = ""
    max_count = 0
    for w in counts:
        if counts[w] > max_count:
            max_count = counts[w]
            max_word = w
    return max_word

# c)
def palindromeWords(counts):
    palindromes = []
    for w in counts:
        if len(w) >= 2 and w == w[::-1]:
            palindromes.append(w)
    return palindromes

text = "Anna ve Ali kayak yaptı ve Anna çok güldü ve kayak bitti"
counts = wordCount(text)
print(counts)
print("Most common:", mostCommon(counts))
print("Palindromes:", palindromeWords(counts))