"""Append one UTC decision to a pstack TSV, without a shell or a spreadsheet formula."""
import sys
from datetime import datetime, timezone
from pathlib import Path

HEAD = 'ts\tphase\tdecision\twhy\tevidence\tresult'
def clean(cell):
    s = cell.replace('\t',' ').replace('\n',' ').replace('\r',' ').replace('\x00',' ')
    return "'" + s if s.lstrip(' \ufeff').startswith(('=', '+', '-', '@')) else s

def append(filename, *cells):
    dest = Path(filename)
    if dest.is_symlink():
        raise ValueError("Use a regular TSV file")
    if dest.suffix.lower() != '.tsv' or len(cells) != 5:
        raise ValueError("Expected a .tsv file and five values")
    dest.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    line = '\t'.join([now, *(clean(c) for c in cells)]) + '\n'
    with dest.open('a+b') as out:
        out.seek(0,2)
        size = out.tell()
        if size:
            out.seek(0)
            if out.readline(256).decode('utf-8-sig').rstrip('\r\n') != HEAD:
                raise ValueError("Existing file has a different header")
            out.seek(-1,2)
            if out.read(1) != b'\n':
                line = '\n' + line
        else:
            line = HEAD + '\n' + line
        out.write(line.encode('utf-8'))

if __name__ == '__main__':
    if len(sys.argv) != 7:
        sys.exit("usage: python log.py decisions.tsv PHASE DECISION WHY EVIDENCE RESULT")
    append(*sys.argv[1:])
