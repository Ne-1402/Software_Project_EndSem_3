"""Run the reference suite and a one-change seeded mutation in separate processes."""
import csv
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

from model import ROOT, NFR
from test_data import *

SOURCE = ROOT/'reference_implementation'/'rules.py'

def test(module_dir):
    sys.path.insert(0, str(module_dir))
    from rules import Listing, moderation_rule, price_paise, valid_condition, valid_fields
    rows = []

    def record(id_, group, inputs, expected, actual, basis):
        rows.append(dict(id=id_, group=group, input=inputs, expected=expected, actual=actual,
                         basis=basis, status='PASS' if expected==actual else 'FAIL'))

    for key,value,status,paise,rule,basis in PRICE:
        record(key,'price',value,[status,paise],list(price_paise(value)),f'{rule} · {basis}')
    for key,value,expected,basis in CONDITION:
        record(key,'condition',value,expected,valid_condition(value),basis)
    for key,value,expected,basis in TEXT:
        record(key,'fields',value,expected,valid_fields(value),basis)
    for key,args,result,rule in MODERATION:
        record(key,'moderation',args,result,moderation_rule(*args),rule)
    for key,mode,steps,expected,final,basis in SCENARIOS:
        listing = Listing('seller',{'seller','buyer','other'})
        if mode in ('pending','active','reserved','planned'):
            assert listing.submit('seller',BOOK,'20',3)=='submitted'
        if mode in ('active','reserved','planned'):
            assert listing.moderate('mod',True,False,'approve')=='approve'
        if mode in ('reserved','planned'):
            assert listing.reserve('buyer')=='reserved'
        if mode == 'planned':
            listing.set_accepted_plan(10)
        result = [getattr(listing,action)(*args) for action,*args in steps]
        observed = [result,listing.state]
        targets = [expected,final]
        if key in ('SC-03','SC-15'):
            targets.append(['mod','PendingReview','Rejected','Counterfeit'])
            observed.append(list(listing.audit[-1]))
        if key == 'SC-10':
            targets.append([None,[],2])
            observed.append([listing.plan_at,sorted(listing.confirmed),listing.reservation_number])
        if final == 'Sold':
            targets.append('exchange-1')
            observed.append(listing.exchange_id)
        record(key,'scenario',{'fixture':mode,'steps':steps},targets,observed,basis)
    return rows

if __name__=='__main__':
    if len(sys.argv)>1:
        results=test(Path(sys.argv[1]))
        print(json.dumps(results))
        raise SystemExit(int(any(row['status']=='FAIL' for row in results)))

    evidence=ROOT/'evidence'
    good_source=SOURCE.read_text()
    needle='if paise > PRICE_MAX:'
    assert good_source.count(needle)==1
    with tempfile.TemporaryDirectory() as temp:
        mutant=Path(temp)/'rules.py'
        mutant.write_text(good_source.replace(needle,'if paise >= PRICE_MAX:'))
        runs={}
        for mode,directory in [('seeded_pre_fix',temp),('unseeded_post_fix',SOURCE.parent)]:
            process=subprocess.run([sys.executable,'-B',__file__,str(directory)],capture_output=True,text=True)
            if not process.stdout:
                raise RuntimeError(process.stderr)
            runs[mode]={'exit_code':process.returncode,'cases':json.loads(process.stdout)}
    before,after=runs.values()
    failed_before=[r['id'] for r in before['cases'] if r['status']=='FAIL']
    failed_after=[r['id'] for r in after['cases'] if r['status']=='FAIL']
    assert before['exit_code']==1 and failed_before==['P06']
    assert after['exit_code']==0 and not failed_after
    real_count=0
    defect_rows=[
        ('SD-01','Seeded defect','BR-01 / P06','Major','Pre-release mutation demo','Removed in demonstrated fixed variant',
         'seeded_pre_fix:P06 FAIL','unseeded_post_fix:P06 PASS','Intentional > to >= mutation of the upper price guard'),
        ('IE-01','Illustrative escape','BR-09 / WEB-07','Major','Illustrated pilot day 12','Illustrative open',
         'None','None','Hypothetical private enquiry disclosure, no execution'),
    ]
    with (evidence/'defects.csv').open('w',newline='',encoding='utf-8') as f:
        csv.writer(f).writerows([('ID','Provenance','Rule / case','Severity','Detection stage','Status','Pre-fix evidence','Retest','Notes'),*defect_rows])
    plan=[dict(id=i,requirement=req,procedure=case,expected=expect,actual=None,status=status)
          for i,req,case,expect,status in PRODUCT]
    plan.extend(dict(id=n[6],requirement=n[0],procedure=n[3],expected=n[4],actual=None,status='Planned') for n in NFR)
    nloc=sum(bool(line.strip() and not line.lstrip().startswith('#')) for line in good_source.splitlines())
    bundle={'environment':{'python':platform.python_version(),'os':platform.system(),'command':'python3 -B scripts/run_tests.py'},
            'runs':runs}
    (evidence/'test_runs.json').write_text(json.dumps(bundle,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    source=ROOT/'sources'/'test_cases.json'
    cases=[{k:v for k,v in case.items() if k not in ('actual','status')} for case in after['cases']]
    source.write_text(json.dumps({'local_cases':cases,'product_cases':plan},indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    metrics={'executed_local_cases':len(after['cases']),'reference_passes':len(after['cases'])-len(failed_after),
             'pre_fix_failures':failed_before,'confirmed_observed_real_defects':real_count,'real_defect_rows':[],
             'size_source':'reference_implementation/rules.py','size_method':'physical nonblank lines not beginning with # after left trim (including docstrings and imports)',
             'counted_lines':nloc,'kloc':nloc/1000,'observed_real_defects_per_kloc':real_count/(nloc/1000),
             'seeded_variant_defects_per_kloc':1/(nloc/1000),'empirical_dre_percent':None,
             'illustrative_dre_percent':100*1/(1+1),'illustrative_dre_source_rows':['SD-01','IE-01'],
             'illustrative_window':'Removed by release boundary plus illustrated escapes through pilot day 30',
             'production_observation':'None'}
    (evidence/'metrics.json').write_text(json.dumps(metrics,indent=2)+'\n',encoding='utf-8')
    print(f"{len(after['cases'])} reference tests passed. Seeded pre-fix detected P06; clean variant retest passed.")
