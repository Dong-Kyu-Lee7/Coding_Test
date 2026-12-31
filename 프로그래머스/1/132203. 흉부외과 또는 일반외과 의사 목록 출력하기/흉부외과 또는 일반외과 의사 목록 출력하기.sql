-- 코드를 입력하세요
select dr_name, dr_id, mcdp_cd, left(hire_ymd,10) hire_ymd
from doctor
where mcdp_cd = 'cs' or mcdp_cd = 'gs'
order by hire_ymd desc, dr_name asc