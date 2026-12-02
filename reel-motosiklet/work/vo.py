import soundfile as sf, json
from kokoro_onnx import Kokoro
K='/tmp/claude-0/-home-user-test/34148257-7c23-5c62-9252-8ea99b0766ee/scratchpad/kokoro/'
k=Kokoro(K+'kokoro-v1.0.int8.onnx',K+'voices-v1.0.bin')
L=["Hop on! Let's ride to Brew and Savour.",
   "Cruise down MacArthur Highway, in Capas, Tarlac.",
   "Keep going to Barangay Santo Domingo Two.",
   "Spot the K K K Turbo gas station? Turn in!",
   "You made it! Brew and Savour Coffee House, right inside.",
   "Tara, kape tayo!"]
out={}
for i,l in enumerate(L):
    s,sr=k.create(l,voice='af_heart',speed=1.05,lang='en-us'); sf.write(f'vo{i}.wav',s,sr); out[i]=round(len(s)/sr,2)
print(json.dumps(out))
