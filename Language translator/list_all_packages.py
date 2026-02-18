import argostranslate.package

argostranslate.package.update_package_index()
available = argostranslate.package.get_available_packages()

print(f"Total available packages: {len(available)}")
for p in available:
    print(f"{p.from_code} -> {p.to_code}")
