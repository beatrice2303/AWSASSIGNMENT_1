# ── TASK 1 ──
def create_entity(name, hp, mp, level=1):
    return {"name": name, "hp": hp, "mp": mp, "level": level}

# ── TASK 2 ──
def status_line(entity):
    return f"{entity['name']:<10} | HP: {entity['hp']} | MP: {entity['mp']} | LVL: {entity['level']}"

# ── TASK 3 ──
def calculate_damage(base, multiplier=1.0, critical=False):
    damage = int(base * multiplier)
    if critical:
        damage *= 2
    return damage

# ── TASK 4 ──
def analyze_party(*entities):
    if not entities:
        return 0, 0, 0.0
    total_hp = sum(e.get("hp",0) for e in entities)
    total_mp = sum(e.get("mp",0) for e in entities)
    avg_lvl = round(sum(e.get("level",0) for e in entities) / len(entities), 1)
    return total_hp, total_mp, avg_lvl

# ── TASK 5 ──
def apply_buffs(entity, **buffs):
    for k,v in buffs.items():
        entity[k] = entity.get(k,0) + v
    return entity

# ── TASK 6 ──
spellbook.init("Apprentice")

# ── TASK 7 ──
fireball_result = spellbook.cast("fireball", target=villain, power=20)

# ── TASK 8 ──
boosted_power = spellbook.amplify(original_power, 2.0)

# ── TASK 9 ──
freeze_fn = spellbook.lookup("freeze")
freeze_fn(hero, duration=4)

# ── TASK 10 ──
def setup_combat_session(session_name, max_rounds=10):
    return {"name": session_name, "max_rounds": max_rounds, "round": 0, "log": [], "active": True}