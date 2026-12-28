"""Validate a film-studio JSON manifest. Standard library only; no media inspection."""
import json, sys
from pathlib import Path

def check(m):
    errors=[]
    def need(cond,msg):
        if not cond: errors.append(msg)
    def integer(v): return type(v) is int
    if not isinstance(m,dict): return ['manifest must be an object']
    for k in ('project_id','episode_id'):
        need(isinstance(m.get(k),str) and bool(m[k].strip()),f'missing {k}')
    fps=m.get('fps'); total=m.get('target_frames'); stage=m.get('stage')
    need(integer(fps) and fps>0,'fps must be a positive integer')
    need(integer(total) and total>0,'target_frames must be a positive integer')
    need(stage in [f'G{i}' for i in range(9)],'unknown stage')
    for k in ('assets','shots','issues'):
        if not isinstance(m.get(k),list): errors.append(f'{k} must be a list')
        elif not all(isinstance(x,dict) for x in m[k]): errors.append(f'{k} must contain objects')
    if errors: return errors
    assets={}; shots=set(); issues=set(); cursor=0
    for a in m['assets']:
        id=a.get('id'); valid=isinstance(id,str) and bool(id)
        need(valid and id not in assets,f'invalid/duplicate asset {id}')
        if not valid: continue
        assets[id]=a
        need(isinstance(a.get('version'),str) and bool(a['version']),f'{id}: missing asset version')
        need(type(a.get('approved')) is bool,f'{id}: approved must be boolean')
    need(bool(m['shots']),'no shots')
    for s in m['shots']:
        id=s.get('id'); valid=isinstance(id,str) and bool(id)
        need(valid and id not in shots,f'invalid/duplicate shot {id}')
        if valid: shots.add(id)
        a,b=s.get('start_frame'),s.get('end_frame')
        if integer(a) and integer(b):
            need(a==cursor and b>a,f'{id}: gap, overlap or invalid duration'); cursor=b
        else: errors.append(f'{id}: frame positions must be integers')
        refs=s.get('asset_ids')
        need(isinstance(refs,list) and bool(refs) and all(isinstance(r,str) and r in assets for r in refs),f'{id}: missing/unknown assets')
        need(s.get('status') in ['draft','ready','blocked','unverified','approved'],f'{id}: invalid status')
        need(isinstance(s.get('version'),str) and bool(s['version']),f'{id}: missing version')
        if s.get('status')=='approved':
            need(bool(s.get('evidence')),f'{id}: approved without evidence')
            need(isinstance(refs,list) and all(isinstance(r,str) and assets.get(r,{}).get('approved') is True for r in refs),f'{id}: approved with unfrozen asset')
    need(cursor==total,'shot durations do not match target_frames')
    for i in m['issues']:
        id=i.get('id'); valid=isinstance(id,str) and bool(id)
        need(valid and id not in issues,f'invalid/duplicate issue {id}')
        if valid: issues.add(id)
        need(isinstance(i.get('shot_id'),str) and i['shot_id'] in shots,f'{id}: unknown shot')
        need(i.get('severity') in ['P0','P1','P2'],f'{id}: invalid severity')
        need(i.get('status') in ['open','closed'],f'{id}: invalid status')
        if i.get('status')=='closed': need(bool(i.get('retest_evidence')),f'{id}: closed without retest evidence')
    approvals=m.get('approval_evidence',{})
    need(isinstance(approvals,dict),'approval_evidence must be object')
    if stage in ['G5','G6','G7','G8']:
        need(isinstance(approvals,dict) and all(bool(approvals.get(g)) for g in ['G0','G1','G2','G3','G4']), 'missing prerequisite approval evidence G0-G4')
        need(all(a.get('approved') is True for a in assets.values()),'assets not frozen')
    if stage=='G8':
        need(isinstance(approvals,dict) and all(bool(approvals.get(g)) for g in ['G5','G6','G7']), 'missing prerequisite approval evidence G5-G7')
        need(all(s.get('status')=='approved' for s in m['shots']),'not all shots approved')
        need(not any(i.get('severity') in ['P0','P1'] and i.get('status')!='closed' for i in m['issues']),'unclosed blocking defects')
    return errors

if __name__=='__main__':
    if len(sys.argv)!=2:
        print('Usage: python check_manifest.py manifest.json'); sys.exit(2)
    try: data=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except (OSError,ValueError) as exc:
        print(f'ERROR: {exc}'); sys.exit(2)
    errors=check(data)
    if errors:
        print('FAIL\n'+'\n'.join('- '+e for e in errors)); sys.exit(1)
    print('PASS: structural checks only; actual media and approvals remain to be verified.')
