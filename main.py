import os

Version = input("Version: ")
How_Much_To_Update = int(input("How much Mods do you want to update?: "))

# Collect all the mod entry lines first
mod_lines = []

for i in range(How_Much_To_Update):
    print(f"\n--- Mod {i + 1} ---")
    mod_name = input("Mod Name: ")
    mod_pre_version = input("Mod Version: ")
    mod_version = input("Mod Updated Version: ")
    
    # Automatically wrap fabric (or FABRIC, Fabric) with underscores if it's there and doesn't already have them
    if "fabric" in mod_pre_version.lower() and "_fabric_" not in mod_pre_version:
        mod_pre_version = mod_pre_version.replace("fabric", "_fabric_")
    if "fabric" in mod_version.lower() and "_fabric_" not in mod_version:
        mod_version = mod_version.replace("fabric", "_fabric_")
    
    # Format the individual mod line
    line = f"**{mod_name} Updated :** from {mod_pre_version} to {mod_version}"
    mod_lines.append(line)

# Combine the version header and the mod lines (No backslash on the version header)
changelog_content = [f"### Version {Version}\n"]

for index, mod_line in enumerate(mod_lines):
    # Check if this is NOT the last mod in the list
    if index < len(mod_lines) - 1:
        changelog_content.append(f"{mod_line}\\\n")
    else:
        changelog_content.append(f"{mod_line}\n")

desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
file_path = os.path.join(desktop_path, "Modpack Editor.txt")

# Write everything to the text file on the Desktop
with open(file_path, "w", encoding="utf-8") as file:
    file.writelines(changelog_content)

print(f"\nChangelog saved successfully to your Desktop!")