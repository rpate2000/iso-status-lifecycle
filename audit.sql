WITH route AS (
 SELECT id,seq,status,minute, LAG(status) OVER(PARTITION BY id ORDER BY seq) AS prior FROM event
), decision AS (
 SELECT id, MIN(minute) AS start, MAX(minute) AS finish,
 MAX(CASE WHEN prior IN ('RJCT','ACSC') THEN 1 ELSE 0 END) AS reopened,
 MAX(CASE WHEN seq=4 AND status='RJCT' THEN 1 ELSE 0 END) AS rejected
 FROM route GROUP BY id
)
SELECT corridor, week, amount/10000 AS band, (finish-start)/15 AS delay,
 reopened,rejected,COUNT(*) FROM payment JOIN decision USING(id)
GROUP BY 1,2,3,4,5,6 ORDER BY 1,2,3,4,5,6;
