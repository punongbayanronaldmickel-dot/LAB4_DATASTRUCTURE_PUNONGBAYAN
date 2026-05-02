# Student Identity
LAST_NAME = "PUNONGBAYAN"
STUDENT_ID = "TUPM-25-0707"

# Derive computational parameters
seed_digit = int(STUDENT_ID[-1])
id_checksum = sum(int(d) for d in STUDENT_ID if d.isdigit())
vector_dim = len(LAST_NAME)

# Encapsulated system state
sys_config = {
    "operator": LAST_NAME,
    "auth_id": STUDENT_ID,
    "base_seed": seed_digit,
    "checksum": id_checksum,
    "vector_dim": vector_dim,
    "status": "INITIALIZED"
}

# Display output
print("=== SYSTEM CONFIGURATION ===")
for key, value in sys_config.items():
    print(f"{key.upper()}: {value}")

# =========================
# TASK 5: LIST OPERATIONS
# =========================

base_val = sys_config["base_seed"]

number_sequence = [
    base_val,
    base_val + 15,
    sys_config["checksum"]
]

print(f"Initial Sequence: {number_sequence}")

# Append operation
number_sequence.append(base_val + 20)
print(f"After Append: {number_sequence}")


# =========================
# TASK 6: SEQUENTIAL OPS
# =========================

new_numbers = [
    base_val + 5,
    sys_config["vector_dim"],
    base_val
]

number_sequence.extend(new_numbers)
print(f"After Extend: {number_sequence}")

# Count occurrences
base_count = number_sequence.count(base_val)
print(f"Occurrences of {base_val}: {base_count}")

# Sort list
number_sequence.sort()
print(f"Sorted Sequence: {number_sequence}")

# =========================
# TASK 7: TUPLES (IMMUTABLE)
# =========================

# Define immutable tuple
fixed_coordinates = (
    sys_config["vector_dim"],
    sys_config["base_seed"],
    0
)

print(f"Fixed Coordinates: {fixed_coordinates}")

# Unpack tuple
x_val, y_val, z_val = fixed_coordinates
print(f"Unpacked Values -> X: {x_val}, Y: {y_val}, Z: {z_val}")

# Attempt modification (should fail)
print("\nAttempting modification...")
try:
    fixed_coordinates[0] = 99
except TypeError as error_msg:
    print(f"Modification Error: {error_msg}")

# =========================
# TASK 8: DICTIONARY MAPPING
# =========================

# Create structured payload dictionary
data_payload = {
    "identifier": sys_config["auth_id"],
    "dimension": sys_config["vector_dim"],
    "status": "active"
}

# Display key-value pairs
print("--- Payload Data ---")
for key, value in data_payload.items():
    print(f"{key.capitalize()}: {value}")

# Add new key-value pair dynamically
data_payload["efficiency_rating"] = 98.5

print(f"\nUpdated Payload: {data_payload}")

# =========================
# TASK 9: SET (DE-DUPLICATION)
# =========================

base_val = sys_config["base_seed"]

# List with duplicates
raw_data = [
    base_val,
    base_val + 5,
    base_val,
    sys_config["vector_dim"],
    base_val + 5
]

print(f"Raw List (with duplicates): {raw_data}")

# Convert to set (removes duplicates automatically)
unique_data = set(raw_data)

print(f"Unique Set: {unique_data}")

# =========================
# TASK 10: SET OPERATIONS
# =========================

# Secondary reference set
reference_set = {
    base_val,
    base_val + 10,
    base_val + 20
}

print(f"Reference Set: {reference_set}")

# Intersection (common elements)
common_elements = unique_data.intersection(reference_set)

# Union (all unique elements)
combined_elements = unique_data.union(reference_set)

print(f"Intersection (Common): {common_elements}")
print(f"Union (Combined): {combined_elements}")

# =========================
# TASK 11: ARRAY MODULE
# =========================

import array

# Integer array (type 'i' = integer)
number_array = array.array(
    'i',
    [sys_config["base_seed"], sys_config["vector_dim"], 100]
)

print(f"Integer Array: {number_array}")

# Attempt invalid append (should fail)
print("\nAttempting to append a string...")
try:
    number_array.append("invalid")
except TypeError as error_msg:
    print(f"Type Error: {error_msg}")


# =========================
# TASK 12: LIST COMPREHENSION
# =========================

base_val = sys_config["base_seed"]

# Generate list using comprehension
generated_list = [(x * base_val) for x in range(1, 6)]
print(f"Generated Comprehension: {generated_list}")

# Filter values greater than 15
filtered_list = [x for x in generated_list if x > 15]
print(f"Filtered Comprehension (Values > 15): {filtered_list}")

# =========================
# TASK 13: DEQUE
# =========================

from collections import deque

# Initialize deque
data_queue = deque([
    sys_config["base_seed"],
    sys_config["vector_dim"]
])

print(f"Initial Deque: {data_queue}")

# Append to both ends
data_queue.append(100)
data_queue.appendleft(200)

print(f"After Appends: {data_queue}")

# Remove from left
data_queue.popleft()

print(f"Final Deque (After Popleft): {data_queue}")


# =========================
# TASK 14: DEFAULTDICT
# =========================

from collections import defaultdict

# Default dictionary with int (default = 0)
default_data = defaultdict(int)

# Existing key
default_data['active_key'] = sys_config["vector_dim"]
print(f"Existing Key Value: {default_data['active_key']}")

# Missing key (auto-generated)
print(f"Missing Key Value (Auto-generated): {default_data['unknown_key']}")