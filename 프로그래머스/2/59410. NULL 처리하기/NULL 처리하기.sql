-- 코드를 입력하세요
select a.animal_type, ifnull(a.name, 'No name') name, a.sex_upon_intake
from animal_ins a
