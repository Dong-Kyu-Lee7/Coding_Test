-- 코드를 입력하세요
select a.animal_id, a.name, substr(a.datetime,1,10) 날짜
from animal_ins a
order by animal_id asc