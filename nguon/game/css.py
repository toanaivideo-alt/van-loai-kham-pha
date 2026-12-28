import re
h='/home/claude/game/site/play.html';t=open(h).read();c=open('/home/claude/game/moi.css').read().rstrip()+chr(10)+open('/home/claude/game/moi_dt.css').read()
i=t.index('#an{position:absolute');j=t.index('</style>',i);t=t[:i]+c[c.index('#an{position:absolute'):].rstrip()+t[j:];open(h,'w').write(t);print('css ok')
