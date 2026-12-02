p="proj/index.html"; s=open(p).read()
a='<div class="px">${p1}</div><div class="ch ${c1[0] === "▲" ? "up" : "dn"}">${c1}</div>'
assert a in s
s=s.replace(a,'<div class="pr"><div class="px">${p1}</div><div class="ch ${c1[0] === "▲" ? "up" : "dn"}">${c1}</div></div>')
import re
s=re.sub(r"const place = \(p\) => \{[^\n]*\};", "const place = () => {};", s)
open(p,"w").write(s)
