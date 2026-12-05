import re

p = 'README.md'
s = open(p).read()

start = s.index('<table width="100%">')
end = s.index('</table>', start) + len('</table>')
table = s[start:end]

cells = re.findall(r'<td\b[^>]*>.*?</td>', table, re.S)
assert len(cells) == 8, len(cells)

KEYS = [('AEGISPENTEST', 'aegis'), ('IPS', 'ips-by-ml'), ('UEBA', 'ueba'),
        ('NURSING', 'nursing'), ('TAEKWONDO', 'taekwondo'),
        ('WEDDING', 'wedding'), ('CHATBOT', 'chatbot'), ('MOSTAKBAL', 'mostakbal')]


def key_for(c):
    low = re.search(r'<h3>([^<]+)', c).group(1).lower()
    for k, needle in KEYS:
        if needle in low:
            return k
    raise SystemExit('no key for ' + low)


by = {key_for(c): c for c in cells}
assert len(by) == 8, list(by)


def full(c):
    head = re.match(r'<td\b[^>]*>', c).group(0)
    return '<td colspan="2" align="center" valign="top">' + c[len(head):]


def half(c):
    head = re.match(r'<td\b[^>]*>', c).group(0)
    return '<td width="50%" align="center" valign="top">' + c[len(head):]


rows = [['AEGIS'], ['IPS', 'UEBA'], ['NURSING', 'TAEKWONDO'],
        ['WEDDING', 'CHATBOT'], ['MOSTAKBAL']]

out = ['<table width="100%">']
for row in rows:
    out.append('<tr>')
    for k in row:
        out.append(full(by[k]) if len(row) == 1 else half(by[k]))
    out.append('</tr>')
new_table = '\n'.join(out)

s = s[:start] + new_table + s[end:]
open(p, 'w').write(s)
print('rows rebuilt; tr', s.count('<tr>'), s.count('</tr>'), 'td', len(re.findall(r'<td\b', s)))
