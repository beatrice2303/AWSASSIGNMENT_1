# ── TASK 1 ──
def deal_damage(target, amount):
    target["hp"] -= amount
    # returns None implicitly

# ── TASK 2 ──
def try_to_rename(name, new_name):
    return new_name

# ── TASK 3 ──
def add_status(entity, status):
    entity["inventory"].append(status)
    # returns None implicitly

# ── TASK 4 ──
def clone_entity(entity):
    return copy.deepcopy(entity)

# ── TASK 5 ──
def remove_defeated(roster):
    return [e for e in roster if sg(e,"hp",0) > 0]

# ── TASK 6 ──
def scale_stats(entity, factor):
    scaled = entity.copy()          # shallow copy
    scaled["hp"] = int(entity["hp"] * factor)
    return scaled

# ── TASK 7 ──
def merge_inventories(inv_a, inv_b):
    return list(inv_a) + list(inv_b)

# ── TASK 8 ──
def transfer_item(source, target, item):
    if item in source["inventory"]:
        source["inventory"].remove(item)
        target["inventory"].append(item)
        return True
    else:
        return False