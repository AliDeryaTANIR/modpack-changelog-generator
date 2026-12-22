# Modpack Changelog Generator

A lightweight Python CLI tool designed to quickly generate clean, Markdown-formatted changelogs for Minecraft modpacks (such as CurseForge or Modrinth).

## Features

* **Interactive CLI:** Prompts for the modpack version and guides you through entering updated mods one by one.
* **Auto-Formatting for Fabric:** Automatically detects the word `fabric` in version strings and wraps it with underscores (`_fabric_`) to prevent unintended Markdown italic formatting.
* **Ready-to-Use Markdown:** Formats entries with bold mod names and trailing backslashes (`\`) for clean line breaks on platforms like Modrinth, CurseForge and GitHub.
* **Automatic Desktop Export:** Saves the generated output directly to your Desktop as `Modpack Editor.txt`.

## Prerequisites

* Python 3.x (Uses only the built-in `os` module—no external libraries required).

## Usage

1. Clone or download this repository to your computer.
2. Open your terminal or command prompt and navigate to the folder containing the script.
3. Run the script:
   ```bash
   python main.py
   ```
   *(Note: Replace `main.py` with your actual file name if different.)*
4. Follow the on-screen prompts to enter the modpack version, the number of updated mods, and each mod's details.
5. Check your Desktop for the generated **`Modpack Editor.txt`** file.

## Example Output

If you enter version `1.2.0` and update two mods, the generated `Modpack Editor.txt` will look like this:

```markdown
### Version 1.2.0
**Sodium Updated :** from 0.5.8-_fabric_ to 0.5.11-_fabric_\
**Iris Shaders Updated :** from 1.7.0 to 1.7.2
```

## License

This project is open-source and available under the [MIT License](LICENSE).
