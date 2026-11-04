import json

from app.services.disease_info import get_disease_info


with open(
    "app/models/class_indices.json",
    "r",
    encoding="utf-8"
) as file:

    class_indices = json.load(file)


print("\n===== AGRICARE DISEASE KNOWLEDGE CHECK =====\n")

unmatched = []

for index in range(len(class_indices)):

    class_name = class_indices[str(index)]

    info = get_disease_info(class_name)

    category = info["category"]

    print(f"{index + 1:02d}. {class_name}")
    print(f"    Guidance: {category}")

    if category == "General guidance":
        unmatched.append(class_name)


print("\n============================================")

print("Total classes:", len(class_indices))
print("Unmatched classes:", len(unmatched))

if unmatched:
    print("\nClasses requiring additional guidance:")

    for name in unmatched:
        print("-", name)
else:
    print("\nAll classes have disease or healthy guidance!")

print("============================================\n")