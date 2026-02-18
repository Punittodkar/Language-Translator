import argostranslate.package

argostranslate.package.update_package_index()
available_packages = argostranslate.package.get_available_packages()
installed_packages = argostranslate.package.get_installed_packages()

print("Installed Packages:")
for p in installed_packages:
    print(f"{p.from_code} -> {p.to_code}")

print("\nAvailable Marathi Packages:")
for p in available_packages:
    if "mr" in (p.from_code, p.to_code):
        print(f"{p.from_code} -> {p.to_code}")
