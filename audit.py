import sqlite3,json
from pathlib import Path
c=sqlite3.connect(':memory:')
c.executescript("""
CREATE TABLE payment(id INTEGER PRIMARY KEY, corridor INT, week INT, amount INT);
CREATE TABLE event(id INT, seq INT, status TEXT, minute INT);
WITH RECURSIVE x(i) AS (VALUES(1) UNION ALL SELECT i+1 FROM x WHERE i<1500000)
INSERT INTO payment SELECT i,i%4,(i/4)%12, 100+(i*7919)%40000 FROM x;
WITH stages(s) AS (VALUES(1),(2),(3),(4))
INSERT INTO event
SELECT id,s,CASE s WHEN 1 THEN 'RCVD' WHEN 2 THEN CASE WHEN id%19=0 THEN 'RJCT' ELSE 'ACTC' END WHEN 3 THEN CASE WHEN id%17=0 THEN 'ACSC' ELSE 'ACSP' END ELSE CASE WHEN id%23=0 THEN 'RJCT' ELSE 'ACSC' END END,
s*5+CASE WHEN s=4 THEN (id*37)%100 ELSE 0 END FROM payment CROSS JOIN stages;
""")
q=Path('audit.sql').read_text()
assert c.execute('select count(*) from event').fetchone()[0]==6000000
assert c.execute('select count(*) from event join payment using(id)').fetchone()[0]==6000000
assert c.execute('select count(*) from (select id from event group by id having count(*)!=4 or count(distinct seq)!=4)').fetchone()[0]==0
rows=c.execute(q).fetchall()
assert sum(r[-1] for r in rows)==1500000
assert sum(r[-1] for r in rows if r[4])==1500000//19+1500000//17-1500000//323
Path('docs/data.js').write_text('const DATA='+json.dumps(rows,separators=(',',':'))+';')
Path('plan.txt').write_text('\n'.join(str(r) for r in c.execute('explain query plan '+q)))
print(len(rows),sum(r[-1] for r in rows if r[4]))
