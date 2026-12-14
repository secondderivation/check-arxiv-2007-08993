# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '5ea237e06bf79d8add56168d379fc37f333b50dbec81251c634158502f23f0f1', 'input fingerprint')
data = json.loads(raw)
for product in data:
    rows = product['comparisons']
    check(len(rows) == 12, 'three means, three errors, six covariance elements')
    for row in rows:
        printed = row['printed']
        digits = -Decimal(printed).as_tuple().exponent
        check(round(row['release'], digits) == float(printed), row['item'])
    print([r['release'] for r in rows if r['item'].startswith('value ')])
print('PASS: selected summary calculations')
