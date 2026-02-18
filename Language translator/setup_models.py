from argostranslate import package

package.update_package_index()
available = package.get_available_packages()

pairs = [
    ("en", "hi"), ("hi", "en"),

    ("en", "fr"), ("fr", "en"),
    ("en", "es"), ("es", "en"),
    ("en", "ja"), ("ja", "en"),
]

for p in available:
    if (p.from_code, p.to_code) in pairs:
        print(f"Installing {p.from_code} -> {p.to_code}")
        package.install_from_path(p.download())
