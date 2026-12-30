"""Read a GitHub pull request once using gh, or summarize a saved API result offline."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

FIELDS='number,url,state,headRefOid,baseRefName,mergeStateStatus,reviewDecision,statusCheckRollup,mergedAt,isDraft'

def summarize(pr):
    checks = {'pass':0, 'failed':0, 'pending':0, 'other':0}
    for check in pr.get('statusCheckRollup') or []:
        status = check.get('status')
        result = check.get('conclusion') or check.get('state')
        if status and status != 'COMPLETED':
            kind = 'pending'
        elif result=='SUCCESS':
            kind = 'pass'
        elif result in ('FAILURE','ERROR','TIMED_OUT','ACTION_REQUIRED','CANCELLED','STARTUP_FAILURE'):
            kind = 'failed'
        elif result in ('EXPECTED','PENDING'):
            kind = 'pending'
        else:
            kind = 'other'
        checks[kind] += 1
    return dict({k:pr.get(k) for k in FIELDS.split(',') if k!='statusCheckRollup'},checks=checks,
                unresolved_threads='not inspected', independent_verification='not inspected')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    src=ap.add_mutually_exclusive_group(required=True)
    src.add_argument('--pr',type=int,help='Number in the repository in the current directory')
    src.add_argument('--json-file',type=Path,help='Offline gh pr view JSON')
    opts=ap.parse_args()
    if opts.json_file:
        raw=opts.json_file.read_text(encoding='utf-8-sig')
    else:
        if opts.pr<=0:
            ap.error('PR number must be positive')
        try:
            raw=subprocess.check_output(['gh','pr','view',str(opts.pr),'--json',FIELDS],timeout=45)
        except (OSError,subprocess.SubprocessError):
            sys.exit('Cannot query gh. Check the local repository, gh, and access, or use a connected forge.')
    data=json.loads(raw)
    if not isinstance(data,dict) or not data.get('state') or not data.get('headRefOid'):
        sys.exit('Incomplete PR data')
    print(json.dumps(summarize(data),indent=2))
if __name__=='__main__':
    main()
