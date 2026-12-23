# Lab Equipment Lending System (024)
d1 = 0
d2 = 2
d3 = 4

BORROW_LIMIT = 2 + (d3 % 3)
FINE_PER_DAY = 20 + (5 * d2)
GRACE = 1 + (d1 % 2)
BLOCK_LIMIT = 200 + (10 * (d1 + d2 + d3))


# ===== Stage 6: Linked list for history =====
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def display(self):
        if self.head is None:
            print("No history.")
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next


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
                     "fine": 0, "loans": [], "history": LinkedList()}


# ===== Stage 2: Borrow and return =====
def find_item(code):
    for item in items:
        if item["code"] == code:
            return item
    return None


# ===== Stage 3: Fine and blocking =====
def chargeable_days(due_day, return_day):
    count = 0
    for day in range(due_day + 1, return_day + 1):
        if day % 7 != 1:      # 1, 8, 15, 22, 29 are Sundays
            count += 1
    return max(count - GRACE, 0)


# ===== Stage 4: Waiting list =====
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, value):
        self.items.append(value)

    def remove(self, value):
        self.items.remove(value)


# ===== Stage 5: Undo =====
class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()


waiting_list = Queue()
undo_stack = Stack()


def take_snapshot():
    stock = {}
    for item in items:
        stock[item["code"]] = (item["quantity"], item["borrowed"], item["times"])
    accounts = {}
    for sid in students:
        accounts[sid] = (students[sid]["fine"], students[sid]["loans"][:])
    return stock, accounts


def undo():
    action = undo_stack.pop()
    if action is None:
        print("Nothing to undo.")
        return
    stock, accounts, request, position = action
    for item in items:
        item["quantity"], item["borrowed"], item["times"] = stock[item["code"]]
    for sid in students:
        old_fine, old_loans = accounts[sid]
        if students[sid]["fine"] != old_fine or students[sid]["loans"] != old_loans:
            students[sid]["history"].insert("Last action was undone")
        students[sid]["fine"] = old_fine
        students[sid]["loans"] = old_loans
    if request is not None:
        waiting_list.items.insert(position, request)
    print("Last action undone.")


def give_item(sid, code, due_day):
    item = find_item(code)
    item["quantity"] -= 1
    item["borrowed"] += 1
    item["times"] += 1
    students[sid]["loans"].append({"code": code, "due": due_day})
    students[sid]["history"].insert("Borrowed " + code + ", due on " + str(due_day))


def give_to_waiting(code, day):
    # final-year students first, then others, each in asking order
    for wanted in [True, False]:
        for request in waiting_list.items:
            sid = request[0]
            s = students[sid]
            if (request[1] == code and s["final_year"] == wanted
                    and s["fine"] <= BLOCK_LIMIT
                    and len(s["loans"]) < BORROW_LIMIT):
                position = waiting_list.items.index(request)
                waiting_list.remove(request)
                give_item(sid, code, min(day + 7, 30))
                print("Item given to", s["name"])
                return request, position
    return None, 0


def borrow(sid, codes, due_day):
    if sid not in students:
        print("Student does not exist.")
        return
    if students[sid]["fine"] > BLOCK_LIMIT:
        print("Blocked: unpaid fine is more than Rs.", BLOCK_LIMIT)
        return
    if len(students[sid]["loans"]) + len(codes) > BORROW_LIMIT:
        print("Borrowing limit is", BORROW_LIMIT)
        return
    if len(set(codes)) != len(codes):
        print("Same item code entered twice.")
        return
    for code in codes:
        if code not in item_codes:
            print("Invalid item code:", code)
            return

    # all or nothing: check every item first
    available = True
    for code in codes:
        if find_item(code)["quantity"] == 0:
            available = False
            print(code, "not available. Added to waiting list.")
            if (sid, code) not in waiting_list.items:
                waiting_list.enqueue((sid, code))
    if not available:
        return

    stock, accounts = take_snapshot()
    undo_stack.push((stock, accounts, None, 0))
    for code in codes:
        give_item(sid, code, due_day)
    print("Borrowed successfully.")


def return_item(sid, code, return_day):
    if sid not in students:
        print("Student does not exist.")
        return
    for loan in students[sid]["loans"]:
        if loan["code"] == code:
            stock, accounts = take_snapshot()
            days = chargeable_days(loan["due"], return_day)
            fine = days * FINE_PER_DAY
            students[sid]["fine"] += fine
            students[sid]["loans"].remove(loan)
            item = find_item(code)
            item["quantity"] += 1
            item["borrowed"] -= 1
            students[sid]["history"].insert("Returned " + code + ", fine Rs. " + str(fine))
            print("Returned. Days:", days, "Fine: Rs.", fine)
            request, position = give_to_waiting(code, return_day)
            undo_stack.push((stock, accounts, request, position))
            return
    print("This student does not have this item.")


# ===== Stage 7: Reports =====
def top_three():
    copy = items[:]
    for n in range(3):
        best = copy[0]
        for item in copy:
            if item["times"] > best["times"]:
                best = item
        print(n + 1, best["name"], "- borrowed", best["times"], "times")
        copy.remove(best)


def binary_search(code):
    # codes were added in ascending order, so items is already sorted
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid]["code"] == code:
            return items[mid]
        elif items[mid]["code"] < code:
            low = mid + 1
        else:
            high = mid - 1
    return None

if __name__ == "__main__":

    while True:
        print("\n1.Items  2.Borrow  3.Return  4.Waiting list  5.Undo")
        print("6.Students  7.History  8.Search  9.Top 3  0.Exit")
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
            code = input("Item code: ").upper()
            return_item(sid, code, int(input("Return day (1-30): ")))
        elif choice == "4":
            print(waiting_list.items)
        elif choice == "5":
            undo()
        elif choice == "6":
            for sid in students:
                print(sid, students[sid]["name"], "Fine:", students[sid]["fine"],
                    "Items:", len(students[sid]["loans"]))
        elif choice == "7":
            sid = input("Student ID: ").upper()
            if sid in students:
                students[sid]["history"].display()
            else:
                print("Student does not exist.")
        elif choice == "8":
            item = binary_search(input("Item code: ").upper())
            if item is None:
                print("Not found.")
            else:
                print(item["code"], item["name"], "Available:", item["quantity"])
        elif choice == "9":
            top_three()
        elif choice == "0":
            break