import soundfile as sf, numpy as np, json, sys
from kokoro_onnx import Kokoro
K='/tmp/claude-0/-home-user-test/34148257-7c23-5c62-9252-8ea99b0766ee/scratchpad/kokoro/'
k=Kokoro(K+'kokoro-v1.0.int8.onnx',K+'voices-v1.0.bin')
L=["Craving coffee in Capas, Tarlac?",
   "Head to Barangay Santo Domingo Two, along MacArthur Highway.",
   "Look for the K K K Turbo gas station.",
   "Brew and Savour Coffee House is right inside!",
   "Commuting? Just tell the driver: para po, K K K Turbo!",
   "Tara, kape tayo!"]
out={}
for i,l in enumerate(L):
    s,sr=k.create(l,voice='af_heart',speed=1.05,lang='en-us')
    sf.write(f'vo{i}.wav',s,sr); out[i]=len(s)/sr
print(json.dumps(out))
