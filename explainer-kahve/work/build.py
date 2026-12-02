import json
s=open('index.src.html').read().replace('__WORDS__',json.dumps(json.load(open('words.json'))))
open('index.html','w').write(s)
