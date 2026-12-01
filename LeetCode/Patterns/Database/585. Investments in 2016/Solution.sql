-- Write your PostgreSQL query statement below
-- with cte as
--     (select  distinct i1.pid as pid, i1.lat as lat, i1.lon as lon, i1.tiv_2016 as inv
--     from Insurance i1
--     join Insurance i2 on i1.pid <> i2.pid and i1.tiv_2015 = i2.tiv_2015 and i1.lat <> i2.lat and i1.lon <> i2.lon
--     )


-- select * from cte;


select round(sum(tiv_2016)::integer, 2) as tiv_2016
from Insurance
where tiv_2015 in (
    select tiv_2015 
    from Insurance 
    group by tiv_2015
    having count(*) > 1
    )
and (lon, lat) in (
    select lon, lat
    from Insurance
    group by lon, lat
    having count(*) = 1
)
