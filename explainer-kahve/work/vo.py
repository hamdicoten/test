import soundfile as sf, json
from kokoro_onnx import Kokoro
K='/tmp/claude-0/-home-user-test/34148257-7c23-5c62-9252-8ea99b0766ee/scratchpad/kokoro/'
k=Kokoro(K+'kokoro-v1.0.int8.onnx',K+'voices-v1.0.bin')
L=["Ever wondered what goes into your cup at Brew and Savour?",
   "It all starts with carefully roasted coffee beans. Rich, bold, and full of flavor.",
   "We grind them fresh for every order, so nothing loses its aroma.",
   "Then we pack the grounds firmly and evenly. That's the secret to a balanced shot.",
   "Hot water flows through under pressure, pulling out a golden shot of espresso.",
   "Next, we steam fresh milk until it's silky and smooth.",
   "A gentle pour, a little heart, and your latte is ready.",
   "Made fresh, made with love. Tara, kape tayo at Brew and Savour!"]
out={}
for i,l in enumerate(L):
    s,sr=k.create(l,voice='af_heart',speed=1.0,lang='en-us'); sf.write(f'vo{i}.wav',s,sr); out[i]=round(len(s)/sr,2)
json.dump(L,open('vo_text.json','w'))
print(json.dumps(out))
