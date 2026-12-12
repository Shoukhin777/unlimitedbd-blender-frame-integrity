# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run,audit
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--directory");a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input limit")
        d=json.loads(b.decode());print(json.dumps(audit(d,a.directory) if a.directory else run(d),indent=2))
    except (ValueError,TypeError,KeyError,OSError):p.error("invalid frame audit")
if __name__=="__main__":main()
