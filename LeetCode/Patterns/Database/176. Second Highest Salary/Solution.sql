-- Write your PostgreSQL query statement below
select  max(x.salary) as SecondHighestSalary
from (select id, salary,
        dense_rank() over(order by salary desc) as dr
    from Employee) x
where x.dr = 2;
