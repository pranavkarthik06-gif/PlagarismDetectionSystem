"""Fix the critical JS bug: broken duplicate updateDates/updateGreeting + swallowed subjectNames."""
import sys
import os
os.environ['PYTHONIOENCODING'] = 'utf-8'

with open("Academic_Resilience_Platform (1).html", "r", encoding="utf-8") as f:
    lines = f.readlines()

total = len(lines)

# Verify we have the right lines by checking content
line_4516 = lines[4515]  # 0-indexed, this is line 4516
line_4519 = lines[4518]  # this is line 4519

has_alex = "Alex" in line_4516
has_subject = "subjectNames" in line_4519

if not has_alex:
    sys.stdout.buffer.write(b"ERROR: Line 4516 does not contain 'Alex'. Aborting.\n")
    sys.stdout.buffer.write(f"Content: {repr(line_4516[:80])}\n".encode('utf-8', 'replace'))
    sys.exit(1)

if not has_subject:
    sys.stdout.buffer.write(b"ERROR: Line 4519 does not contain 'subjectNames'. Aborting.\n")
    sys.exit(1)

sys.stdout.buffer.write(b"Found broken code at expected locations.\n")
sys.stdout.buffer.write(f"Line 4516 has 'Alex': {has_alex}\n".encode())
sys.stdout.buffer.write(f"Line 4519 has 'subjectNames': {has_subject}\n".encode())

# Replace lines 4513-4519 (0-indexed 4512 through 4518 inclusive)
new_lines = [
    "\r\n",
    "    // ────────────────── STUDENT LOGIC ──────────────────\r\n",
    "    const subjectNames = {maths:'Mathematics', physics:'Physics', chemistry:'Chemistry', cs:'Computer Science', biology:'Biology'};\r\n",
]

fixed_lines = lines[:4512] + new_lines + lines[4519:]

sys.stdout.buffer.write(f"Replaced 7 lines (4513-4519) with {len(new_lines)} clean lines\n".encode())
sys.stdout.buffer.write(f"Old total: {total}, New total: {len(fixed_lines)}\n".encode())

with open("Academic_Resilience_Platform (1).html", "w", encoding="utf-8") as f:
    f.writelines(fixed_lines)

sys.stdout.buffer.write(b"File saved successfully!\n")
