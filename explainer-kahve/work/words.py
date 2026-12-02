import whisper, json, re, difflib
STARTS=[0.5,4.5,10.6,16.3,21.8,28.6,34.6,39.8]
L=json.load(open('vo_text.json'))
m=whisper.load_model('base.en')
norm=lambda s:re.sub(r'[^a-z]','',s.lower())
out=[]
for i,text in enumerate(L):
    r=m.transcribe(f'vo{i}.wav',word_timestamps=True,language='en',condition_on_previous_text=False,temperature=0)
    ws=[w for s in r['segments'] for w in s['words']]
    script=text.split()
    A=[norm(x) for x in script]; B=[norm(w['word']) for w in ws]
    times=[None]*len(script)
    for blk in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for k in range(blk.size): times[blk.a+k]=(ws[blk.b+k]['start'],ws[blk.b+k]['end'])
    # interpolate gaps
    end_all=ws[-1]['end'] if ws else 2
    j=0
    while j<len(script):
        if times[j] is None:
            k=j
            while k<len(script) and times[k] is None: k+=1
            a=times[j-1][1] if j>0 else 0.05; b=times[k][0] if k<len(script) else end_all
            n=k-j
            for q in range(n): times[j+q]=(a+(b-a)*q/n,a+(b-a)*(q+1)/n)
            j=k
        else: j+=1
    miss=sum(1 for x in A if x not in B)
    print(i,'matched',len(script)-miss,'/',len(script),'|',' '.join(w['word'].strip() for w in ws))
    for sw,(s,e) in zip(script,times): out.append({'w':sw,'s':round(STARTS[i]+s,3),'e':round(STARTS[i]+e,3),'line':i})
json.dump({'starts':STARTS,'words':out},open('words.json','w'),indent=0)
