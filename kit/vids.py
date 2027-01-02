import json,os
VIDS=json.load(open('vids.json')) if os.path.exists('vids.json') else list(range(2,11))
