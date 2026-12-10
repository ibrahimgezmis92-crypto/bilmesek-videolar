import json,struct,sys
f=open(sys.argv[1],'rb');n=struct.unpack('>Q',f.read(8))[0];man=json.loads(f.read(n))
for i,m in enumerate(man):
    open(f'{sys.argv[2]}/p{i:02d}.mp4','wb').write(f.read(m['n'])); print(i,m['q'],m['slug'])
json.dump(man,open(sys.argv[2]+'/../manifest.json','w'))
