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

for item in items:
    print(item["code"], item["name"], item["quantity"])

for sid in students:
    print(sid, students[sid]["name"])