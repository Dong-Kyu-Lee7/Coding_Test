-- 코드를 입력하세요
select a.animal_id, a.name
from animal_ins a
where instr(a.name, 'el') and a.animal_type = 'dog'
order by a.name, a.animal_id