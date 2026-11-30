-- Write your PostgreSQL query statement below
with friend_count as
    (select requester_id, count(requester_id)
    from RequestAccepted 
    group by requester_id
    union all
    select accepter_id, count(accepter_id)
    from RequestAccepted 
    group by accepter_id
    )

select requester_id as id, sum(count) as num
from friend_count
group by requester_id
order by sum(count) desc
limit 1;