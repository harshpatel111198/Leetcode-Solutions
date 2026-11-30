-- Write your PostgreSQL query statement below
with friend_count as
    (select requester_id
    from RequestAccepted 
    union all
    select accepter_id
    from RequestAccepted 
   
    )

select requester_id as id, count(requester_id) as num
from friend_count
group by requester_id
order by count(requester_id) desc
limit 1;