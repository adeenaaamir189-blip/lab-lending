from main import *


def reset():
    for i in range(10):
        items[i]["quantity"] = quantities[i]
        items[i]["borrowed"] = 0
        items[i]["times"] = 0
    for sid in students:
        students[sid]["fine"] = 0
        students[sid]["loans"] = []
        students[sid]["history"] = LinkedList()
    waiting_list.items.clear()
    undo_stack.items.clear()


def check(name, condition):
    if condition:
        print("PASS -", name)
    else:
        print("FAIL -", name)


reset()
borrow("ST001", ["ITM02401"], 5)
check("1. Borrow reduces stock", find_item("ITM02401")["quantity"] == 2)

reset()
borrow("ST001", ["ITM02401", "ITM02402", "ITM02404", "ITM02405"], 5)
check("2. More than 3 items rejected", len(students["ST001"]["loans"]) == 0)

reset()
borrow("ST001", ["ITM02403"], 5)
borrow("ST002", ["ITM02401", "ITM02403"], 5)
check("3. All or nothing", find_item("ITM02401")["quantity"] == 3)

check("4. Sunday skipped and grace applied", chargeable_days(6, 10) == 2)

reset()
students["ST001"]["fine"] = 261
borrow("ST001", ["ITM02401"], 5)
check("5. Blocked above Rs. 260", len(students["ST001"]["loans"]) == 0)

reset()
borrow("ST001", ["ITM02403"], 5)
borrow("ST003", ["ITM02403"], 9)
borrow("ST002", ["ITM02403"], 9)
return_item("ST001", "ITM02403", 5)
check("6. Final-year student first", len(students["ST002"]["loans"]) == 1)

reset()
borrow("ST001", ["ITM02401"], 2)
return_item("ST001", "ITM02401", 6)
undo()
check("7. Undo restores fine and stock",
      students["ST001"]["fine"] == 0 and find_item("ITM02401")["quantity"] == 2)

check("8. Binary search", binary_search("ITM02410")["name"] == "Multimeter")
