# Gemini beeldgeneratie (native API). Sleutel wordt door de netwerkproxy ingevoegd (network secret x-goog-api-key).
# Gebruik: python3 tools/gemini_image.py <model> "<prompt>" <out.jpg> [aspect 4:5] [size 1K|2K|4K]
# Beste model: gemini-3-pro-image-preview
import json,base64,sys,urllib.request,time
model,prompt,out=sys.argv[1],sys.argv[2],sys.argv[3]
ar=sys.argv[4] if len(sys.argv)>4 else "4:5"
size=sys.argv[5] if len(sys.argv)>5 else "2K"
body={"contents":[{"parts":[{"text":prompt}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":ar,"imageSize":size}}}
req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"proxy-injected"})
t=time.time()
try: d=json.load(urllib.request.urlopen(req,timeout=300))
except urllib.error.HTTPError as e: print(e.code,e.read()[:500].decode()); sys.exit(1)
for p in d['candidates'][0]['content']['parts']:
  if 'inlineData' in p:
    open(out,'wb').write(base64.b64decode(p['inlineData']['data'])); print('saved',out,p['inlineData']['mimeType'],round(time.time()-t),'s'); break
else: print(json.dumps(d)[:500])
