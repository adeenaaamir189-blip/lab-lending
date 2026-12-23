# Lab Equipment Lending System (024)
d1 = 0
d2 = 2
d3 = 4

BORROW_LIMIT = 2 + (d3 % 3)
FINE_PER_DAY = 20 + (5 * d2)
GRACE = 1 + (d1 % 2)
BLOCK_LIMIT = 200 + (10 * (d1 + d2 + d3))

# ===== Stage 1: Store data =====
names = ["Arduino Kit", "Ultrasonic Sensor", "Camera", "Temperature Sensor",
         "Raspberry Pi", "LED Kit", "Breadboard", "Motor Driver",
         "Robotics Kit", "Multimeter"]
quantities = [3, 5, 1, 4, 3, 6, 5, 3, 2, 4]

items = []          # list
item_codes = set()  # set

for i in range(10):
    code = "ITM024" + str(i + 1).zfill(2)
    items.append({"code": code, "name": names[i],
                  "quantity": quantities[i], "borrowed": 0, "times": 0})
    item_codes.add(code)

people = [("Ali", False), ("Ahmed", True), ("Sara", False), ("Ayesha", True),
          ("Usman", False), ("Hassan", True), ("Fatima", False), ("Zain", True)]

students = {}       # dictionary
for i in range(8):
    sid = "ST00" + str(i + 1)
    students[sid] = {"name": people[i][0], "final_year": people[i][1],
                     "fine": 0, "loans": []}

# ===== Stage 2: Borrow and return =====
def find_item(code):
    for item in items:
        if item["code"] == code:
            return item
    return None


def borrow(sid, codes, due_day):
    if sid not in students:
        print("Student does not exist.")
        return
    if len(students[sid]["loans"]) + len(codes) > BORROW_LIMIT:
        print("Borrowing limit is", BORROW_LIMIT)
        return
    if len(set(codes)) != len(codes):
        print("Same item code entered twice.")
        return

    # all or nothing: check every item first
    for code in codes:
        if code not in item_codes or find_item(code)["quantity"] == 0:
            print("Not available:", code)
            return

    for code in codes:
        item = find_item(code)
        item["quantity"] -= 1
        item["borrowed"] += 1
        item["times"] += 1
        students[sid]["loans"].append({"code": code, "due": due_day})
    print("Borrowed successfully.")


def return_item(sid, code):
    if sid not in students:
        print("Student does not exist.")
        return
    for loan in students[sid]["loans"]:
        if loan["code"] == code:
            students[sid]["loans"].remove(loan)
            item = find_item(code)
            item["quantity"] += 1
            item["borrowed"] -= 1
            print("Returned successfully.")
            return
    print("This student does not have this item.")


while True:
    print("\n1.Items  2.Borrow  3.Return  0.Exit")
    choice = input("Choice: ")
    if choice == "1":
        for item in items:
            print(item["code"], item["name"], item["quantity"])
    elif choice == "2":
        sid = input("Student ID: ").upper()
        codes = input("Item codes (comma separated): ").upper().split(",")
        for i in range(len(codes)):
            codes[i] = codes[i].strip()
        borrow(sid, codes, int(input("Due day (1-30): ")))
    elif choice == "3":
        sid = input("Student ID: ").upper()
        return_item(sid, input("Item code: ").upper())
    elif choice == "0":
        break