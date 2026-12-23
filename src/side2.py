import json,os
exec(open('side.py').read().split("add='''")[0])
js=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
p=os.path.expanduser('~/Desktop/iceland-trip-site/index.html')
s=open(p).read()
i=s.find('\n<style>\n#menu')
if i>=0: s=s[:i]+'</html>'
add=open('addon.html').read().replace('__RC__',open('data/rec.json').read()).replace('__L__',js({**json.load(open('data/links_路線.json')),**json.load(open('data/links_名稱.json'))})).replace('__I__',js({**json.load(open('data/intro_路線.json')),**json.load(open('data/intro_名稱.json'))})).replace('__CP__',js(json.load(open('data/pitches.json')))).replace('__LD__',js(json.load(open('data/lead.json')))).replace('__WY__',js(json.load(open('data/why.json')))).replace('__GT__',js(json.load(open('data/got.json')))).replace('__PH__',js(json.load(open('data/photos.json')))).replace('__H__',js(H)).replace('__P__',js(P))
add+=open('banner.html').read()
s=s.replace('</script></html>','</script>\n'+add+'</html>'); assert 'id="side"' in s and 'PITCH' in s
open(p,'w').write(s)
open('side.js','w').write(s.rsplit('<script>',1)[1].split('</script>')[0])
print(len(H),len(P))

