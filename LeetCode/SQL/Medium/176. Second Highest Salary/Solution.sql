# Write your MySQL query statement below
select Max(salary) as SecondHighestSalary from Employee where (select Max(salary) from Employee) > salary;