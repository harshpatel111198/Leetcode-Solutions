-- Write your PostgreSQL query statement below

with cte1 as (select e.name as Employee, e.salary as Salary, d.name as Department, 
dense_rank() over(partition by d.name order by e.salary desc) as rn
from Employee e
join Department d on d.id = e.departmentId)

select Department, Employee, Salary  from cte1
where rn < 4;
