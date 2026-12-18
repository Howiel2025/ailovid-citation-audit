"""Run with Python 3. No dependencies, network, or accounts."""
from pathlib import Path
import json
import sys
domains = [x.lower().strip('.') for x in sys.argv[1:]]
for filename in ('visibility.json', 'erp.json'):
    study = json.loads(Path(__file__).with_name(filename).read_text('utf8'))
    rows = study['rows']
    print(study['label'], study['date'], study['market'])
    for field in ('retrieved', 'cited'):
        hits = [[h for h in row[field] if any(h == d or h.endswith('.'+d)
                 for d in (domains or study['owned']))] for row in rows]
        print(field, 'links', sum(len(row[field]) for row in rows),
              'matching links', sum(map(len, hits)), 'answers with a match',
              sum(bool(row) for row in hits), '/', len(rows))
