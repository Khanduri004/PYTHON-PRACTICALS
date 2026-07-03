attempts = 0
connected = False
while attempts < 3:
    attempts += 1
    print(f"Attempting to connect (try #{attempts})...")
    if attempts == 2:
        connected = True
        print("Connection successful!")
        break

filenames = ["PROD.YML", "settings.json", "app.yaml", "DEV.YML", "conftest.py"]
[f.lower() for f in filenames if f.lower().endswith(".yml")]   
print("YML files:", [f.lower() for f in filenames if f.lower().endswith(".yml")]) 

all_required = {'git', 'docker', 'python'}
environments = {
    'ci-runner': {'git', 'docker'},
    'dev-vm': {'git', 'python', 'vscode'}
}
 
for env, installed in environments.items():
    missing = all_required.difference(installed)
    if missing:
        print(f"Env '{env}' is missing: {sorted(list(missing))}")