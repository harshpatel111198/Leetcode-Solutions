-- Write your PostgreSQL query statement below
with friend_count as
    (select requester_id as id
    from RequestAccepted 
    union all
    select accepter_id as id
    from RequestAccepted 
   
    )

select id, count(*) as num
from friend_count
group by id
order by num desc
limit 1;