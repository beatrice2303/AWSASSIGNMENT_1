# ── TASK 1
specimen_count = 256

# ── TASK 2 ──
radiation_level = 4.728

# ── TASK 3 ──
specimen_code = "SPEC-X-9941"

# ── TASK 4 ──
containment_active = True

# ── TASK 5 ──
pending_analysis = None

# ── TASK 6 ──
sensor_value = int(sensor_raw)

# ── TASK 7 ──
calibration_float = float(calibration_int)

# ── TASK 8 ──
specimen_label = f"Specimen {specimen_code} | Count: {specimen_count} | Radiation: {radiation_level}"

# ── TASK 9 ──
energy = energy * 4
energy = energy - 30
energy = energy // 2

# ── TASK 10 ──
slot_a, slot_b = slot_b, slot_a

# ── TASK 11 ──
starts_with_spec = specimen_code.startswith("SPEC")