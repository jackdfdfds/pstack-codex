"""List worktrees and Git facts only. No network, cleanup, hooks, or transcript access."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

def git(where, *args, allowed=(0,)):
    p = subprocess.run(['git','--no-optional-locks','-c','core.fsmonitor=false','-C',str(where),*args],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    if p.returncode not in allowed:
        raise ValueError(p.stderr.decode('utf-8','replace').strip() or 'git failed')
    return p.stdout.decode('utf-8','strict'), p.returncode

def collect(repo, ref):
    raw, _ = git(repo,'worktree','list','--porcelain','-z')
    try:
        base = git(repo,'rev-parse','--verify','--end-of-options',ref+'^{commit}')[0].strip()
    except ValueError:
        base = None
    common = Path(git(repo,'rev-parse','--path-format=absolute','--git-common-dir')[0].strip()).resolve()
    for num, record in enumerate(raw.strip('\0').split('\0\0')):
        fields = dict((x.partition(' ')[0], x.partition(' ')[2]) for x in record.split('\0') if x)
        w = Path(fields['worktree'])
        row = dict(path=str(w), main=num==0, branch=fields.get('branch'), head=fields.get('HEAD'),
                   base=base, locked='locked' in fields, prunable='prunable' in fields,
                   inside_base=None, local_changes=None, ignored_entries=None, usage='unknown')
        try:
            if 'bare' in fields or not w.is_dir():
                raise ValueError('bare or missing worktree')
            if Path(git(w,'rev-parse','--path-format=absolute','--git-common-dir')[0].strip()).resolve()!=common:
                raise ValueError('worktree belongs to another repository')
            changes,_ = git(w,'status','--porcelain=v1','-z','--no-renames','--untracked-files=normal','--ignored=matching','--ignore-submodules=none')
            entries = [item for item in changes.split('\0') if item]
            row['ignored_entries'] = sum(x.startswith('!! ') for x in entries)
            row['local_changes'] = len(entries)-row['ignored_entries']
            if row['head'] and base:
                row['inside_base'] = git(repo,'merge-base','--is-ancestor',row['head'],base,allowed=(0,1))[1]==0
        except (ValueError,OSError,subprocess.TimeoutExpired) as err:
            row['error']=str(err)
        yield row

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('repo',nargs='?',default='.')
    ap.add_argument('--base',default='origin/HEAD')
    args=ap.parse_args()
    result=list(collect(args.repo,args.base))
    sys.stdout.buffer.write((json.dumps(result,indent=2,ensure_ascii=False)+'\n').encode('utf-8'))
    if not result or any('error' in r or not r['base'] for r in result):
        sys.exit(2)
