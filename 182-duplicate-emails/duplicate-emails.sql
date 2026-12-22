# Write your MySQL query statement below
select email AS Email 
from person group by email
having count(*)>1;