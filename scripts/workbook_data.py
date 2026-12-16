"""Emit structured matrices for the workbook renderer."""
import json
import sys
from model import *

output = dict(TABLES)
output['Inputs'] = [['Case Study 72 work package','O (pd)','M (pd)','P (pd)','MVP decision','WBS link'],*PERT]
output['Capacity'] = [['Driver','Value','Unit','Source'],
                      ['Students',CAPACITY[0],'people','Case statement §1'],
                      ['Daily availability per student',CAPACITY[1],'person-hours / weekday','Case statement §1'],
                      ['Working weekdays',CAPACITY[2],'days / week','Case statement §1'],
                      ['Productive time per person-day',CAPACITY[3],'person-hours / person-day','Case statement §1'],
                      ['Normal weekly capacity',60,'person-hours / week','Derived'],
                      ['Normal weekly capacity',10,'person-days / week','Derived'],
                      ['First exam week',EXAMS[0],'calendar week','Case statement §1'],
                      ['Last exam week',EXAMS[-1],'calendar week','Case statement §1'],
                      ['Exam weekly capacity',0,'person-hours / week','Case statement §1']]
output['Daily allocation']=[['Week','Weekday','Student A (h)','Student B (h)','Student C (h)','Student D (h)'],
                            *[[i//5+1,i%5+1,*row] for i,row in enumerate(daily)]]
output['Summary'] = [
    ['Metric','Value','Unit','Basis'],
    ['Supplied baseline expected effort',24.5,'person-days','All five case rows'],
    ['Supplied baseline expected effort',147,'person-hours','All five case rows'],
    ['Ideal pooled baseline conversion',2.45,'productive team weeks','Full baseline ÷ normal team capacity'],
    ['Supplied packages retained',86,'person-hours','Listing and search, moderation, testing'],
    ['Structured enquiry',12,'person-hours','Assumption T07'],
    ['Campus eligibility',12,'person-hours','Assumption T06'],
    ['Exchange and integration',15,'person-hours','Assumption T08'],
    ['MVP including additions',125,'person-hours','Retained packages and three assumed work packages'],
    ['Planning and closure overhead',49,'person-hours','T01, T02, T03, T10, T11'],
    ['Complete WBS effort',174,'person-hours','Proposed candidate effort'],
    ['Complete WBS effort',29,'person-days','Six-hour person-day'],
    ['Dependency-only finish',28,'working weekdays','Exclusive CPM boundary'],
    ['Resource-feasible finish',31,'working weekdays','Exclusive leveled boundary'],
    ['Calendar completion','Week 7, Day 1','campus workday close','No project effort in Weeks 9–10'],
    ['Budget incl. reserve',25000,'INR','Proposed allocations'],
    ['Unallocated grant',125000,'INR','Funding ceiling less proposed allocations'],
]
output['Schedule inputs']=[['ID','Start idx','Duration (days)','A (h/day)','B (h/day)','C (h/day)','D (h/day)'],
                           *[[key,s,d,*[h.get(person,0) for person in 'ABCD']] for key,l,p,d,h,s,e in TASKS]]
json.dump(output,sys.stdout,ensure_ascii=False)
