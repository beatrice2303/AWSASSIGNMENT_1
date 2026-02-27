# ── TASK 1 ──
rack = ["oscilloscope", "voltmeter", "laser", "power_supply", "multimeter"]

# ── TASK 2 ──
rack[2] = "spectrum_analyzer"

# ── TASK 3 ──
rack.append("signal_gen")
rack.insert(1, "thermal_cam")

# ── TASK 4 ──
rack.remove("voltmeter")

# ── TASK 5 ──
rack_middle = rack[2:5]

# ── TASK 6 ──
rack_upper = [item.upper() for item in rack]

# ── TASK 7 ──
call_stack = []

# ── TASK 8 ──
call_stack.append("main")
call_stack.append("boot_sequence")
call_stack.append("load_firmware")

# ── TASK 9 ──
finished_frame = call_stack.pop()

# ── TASK 10 ──
call_stack.append("run_diagnostics")
call_stack.append("check_memory")

# ── TASK 11 ──
while len(call_stack) > 1:
    call_stack.pop()

# ── TASK 12 ──
transforms = {
    "double"    : lambda x: x * 2,
    "halve"     : lambda x: x / 2,
    "square"    : lambda x: x ** 2,
    "clamp_100" : lambda x: x if x <= 100 else 100
}

# ── TASK 13 ──
doubled_readings = [transforms["double"](x) for x in sensor_readings]

# ── TASK 14 ──
pipeline = [transforms["double"], transforms["clamp_100"]]
pipeline_result = 80
for func in pipeline:
    pipeline_result = func(pipeline_result)