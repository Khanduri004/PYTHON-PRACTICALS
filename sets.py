required_packages = set(["numpy", "pandas", "scikit-learn"])
print(required_packages)
print("Is 'numpy' in the required packages?", "numpy" in required_packages)
print("Is 'matplotlib' in the required packages?", "matplotlib" in required_packages)
required_packages.add("matplotlib")
required_packages.remove("scikit-learn")
print(required_packages)
installed_packages = set(["numpy", "pandas", "matplotlib"])
missing_packages = required_packages - installed_packages
print("Missing packages:", missing_packages)
extra_packages = installed_packages - required_packages
print("Extra packages:", extra_packages)
common_packages = required_packages & installed_packages
print("Common packages:", common_packages)