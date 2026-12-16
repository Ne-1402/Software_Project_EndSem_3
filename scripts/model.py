"""Calculate the schedule, effort, resource checks and risk ranking from the baseline."""
from fractions import Fraction
from pathlib import Path
import csv
import json
import math
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'sources'))
from baseline import *

def csv_write(name, rows):
    with (ROOT / 'sources' / (name + '.csv')).open('w', encoding='utf-8', newline='') as output:
        csv.writer(output).writerows(rows)

def calendar_index(working_day):
    index = working_day
    for week in EXAMS:
        if index >= (week-1)*5:
            index += 5
    return index

def point(boundary, milestone=False):
    weekday = boundary - 1 if milestone else boundary
    week, day = divmod(calendar_index(weekday), 5)
    return f'W{week+1} D{day+1} ' + ('close' if milestone else 'start')

ids = [row[0] for row in TASKS]
pred = {row[0]:row[2].split() for row in TASKS}
dur = {row[0]:row[3] for row in TASKS}
succ = {key:[item for item in ids if key in pred[item]] for key in ids}
tasks = {row[0]:row for row in TASKS}
early, late = {}, {}
for key in ids:
    assert all(parent in early for parent in pred[key]), key
    es = max((early[parent][1] for parent in pred[key]), default=0)
    early[key] = es, es+dur[key]
finish = early[ids[-1]][1]
for key in reversed(ids):
    lf = min((late[child][0] for child in succ[key]), default=finish)
    late[key] = lf-dur[key], lf

daily = [[0.0]*4 for _ in range(55)]
active = {}
for key, label, _, duration, allocation, start, exit_rule in TASKS:
    end = start + duration
    assert all(active[parent][1] <= start for parent in pred[key])
    active[key] = (start, end)
    for prod in range(start, end):
        calendar = calendar_index(prod)
        for person, hours in allocation.items():
            daily[calendar][ord(person)-65] += hours
assert all(0 <= h <= 3+1e-9 for row in daily for h in row)
weekly = [[round(sum(row[i] for row in daily[w:w+5]), 8) for i in range(4)] for w in range(0,len(daily),5)]
assert all(max(row)<=15 and sum(row)<=60 for row in weekly)
assert all(not any(weekly[week-1]) for week in EXAMS)
assert sum(row[3] == 0 for row in TASKS) == 4
assert all(calendar_index(end-1)//5+1 not in EXAMS for _,end in active.values())

pert = [(label, o,m,p,o+4*m+p, Fraction(o+4*m+p,6), Fraction(p-o,6), status,key)
        for label,o,m,p,status,key in PERT]
assert [tuple(row[1:4]) for row in PERT] == [(4,6,12),(3,5,10),(3,4,9),(2,3,6),(3,4,7)]
supplied = sum(row[5] for row in pert)
retained = sum(row[4] for row in pert if row[7]=='Retained')
replacement = sum(tasks[k][3]*sum(tasks[k][4].values()) for k in ['T07','T08'])
wbs_effort = round(sum(map(sum,weekly)),8)
budget = sum(row[1] for row in BUDGET)
assert (supplied,retained,replacement,wbs_effort,budget) == (Fraction(49,2),86,27,174,25000)
assert math.isclose(float(supplied)*6/60,2.45)
for row in pert:
    if row[-1]:
        task = tasks[row[-1]]
        assert math.isclose(task[3]*sum(task[4].values()),row[4])
critical_paths = [[ids[0]]]
while any(path[-1] != ids[-1] for path in critical_paths):
    critical_paths = [
        path+[child] for path in critical_paths
        for child in ([''] if path[-1]==ids[-1] else [
            child for child in succ[path[-1]]
            if early[child][0]==early[path[-1]][1]==late[child][0]])
    ]
    critical_paths = [path[:-1] if not path[-1] else path for path in critical_paths]
ranking = sorted(RISKS,key=lambda r:(-r[3]*r[4],-r[4],r[0]))
risk_rows = [[r[0],r[1],'Student '+r[2],r[3],r[4],r[3]*r[4],i,*r[5:]]
             for i,r in enumerate(ranking,1)]

PERT_ROWS = [['Work package','O (pd)','M (pd)','P (pd)','Weighted sum','Expected (pd)','Expected (h)','SD (pd)','Variance (pd²)','MVP'],
             *[[a,o,m,p,n,float(te),n,float(sd),float(sd*sd),status] for a,o,m,p,n,te,sd,status,_ in pert]]
WBS_ROWS = [['ID','Work package','Predecessors','Duration (working days)','Effort (h)','Owner allocation (h/day)','Exit criteria'],
            *[[k,l,p or '—',d,round(d*sum(h.values()),8),', '.join(f'Student {a} {b:.4g}' for a,b in h.items()) or 'Checkpoint',e]
              for k,l,p,d,h,s,e in TASKS]]
CPM_ROWS = [['ID','Pred','Dur','ES','EF','LS','LF','Float','Critical','Leveled ES','Leveled EF','Work window']]
for k,l,p,d,h,s,e in TASKS:
    es,ef = early[k]
    ls,lf = late[k]
    a,b = active[k]
    CPM_ROWS.append([k,p or '—',d,es,ef,ls,lf,ls-es,'Yes' if es==ls else 'No',a,b,
                     point(b,True) if d==0 else f'{point(a)} – {point(b,True)}'])
RESOURCES = [['Week','Student A (h)','Student B (h)','Student C (h)','Student D (h)','Used (h)','Capacity (h)','Status'],
             *[[idx,*row,round(sum(row),8),0 if idx in EXAMS else 60,'Exam blackout' if idx in EXAMS else 'Normal']
               for idx,row in enumerate(weekly,1)]]
RISK_ROWS = [['ID','Category','Owner','P','I','Score','Rank','Cause–event–effect','Trigger','Response','Contingency','Residual','Review cadence'],*risk_rows]
TRACE = [['Requirement','Priority','Scope','Use case','Design','Test IDs'],
         *[[r[0],r[8],'Deferred' if r[0] in ('FR-11','FR-12') else 'MVP',r[9],r[12],r[11]] for r in FR],
         *[[r[0],r[5],'Product verification planned','—',r[7],r[6]] for r in NFR]]
GANTT = [['ID','Task','Start index','Finish index',*[f'W{i}' for i in range(1,12)]]]
for k,l,_,d,_,s,_ in TASKS:
    e=s+d
    days=[calendar_index(j)//5+1 for j in range(s,e)] if d else [calendar_index(e-1)//5+1]
    GANTT.append([k,l,s,e,*[('◆' if not d else '■') if i in days else ('×' if i in EXAMS else '') for i in range(1,12)]])
REG = [['ID','Provenance','Entry','Confirmation or evidence'],*REGISTER]
BUDGET_ROWS = [['Allocation','INR','Basis'],*BUDGET,['Total incl. reserve',budget,'Proposed ceiling on allocations'],['Grant ceiling',GRANT,'Case statement §1'],['Unallocated',GRANT-budget,'Grant ceiling less all allocations']]
TABLES = {'PERT':PERT_ROWS,'WBS':WBS_ROWS,'CPM':CPM_ROWS,'Resources':RESOURCES,'Gantt':GANTT,
          'Budget':BUDGET_ROWS,'Traceability':TRACE,'Risks':RISK_ROWS,'Assumptions':REG}
if __name__ == '__main__':
    for name,rows in TABLES.items():
        csv_write(name,rows)
    csv_write('Daily_resources',[['Week','Weekday','Student A (h)','Student B (h)','Student C (h)','Student D (h)'],
              *[[n//5+1,n%5+1,*row] for n,row in enumerate(daily)]])
    csv_write('Risk_Register',RISK_ROWS)
    print(json.dumps({'supplied_pd':float(supplied),'supplied_h':147,'capacity_h_week':60,'pooled_weeks':2.45,
                      'retained_h':retained,'replacement_and_exchange_integration_h':replacement,'full_wbs_h':wbs_effort,
                      'cpm_finish':finish,'leveled_finish':active[ids[-1]][1],'critical_paths':critical_paths,
                      'milestones':{k:b for k,(a,b) in active.items() if not dur[k]},'budget_inr':budget},
                     indent=2))
