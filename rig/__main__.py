import argparse
import json
from pathlib import Path
from .assistant import ask


def main():
    cli=argparse.ArgumentParser(description="Hydraulic research lab")
    pick=cli.add_mutually_exclusive_group(required=True)
    pick.add_argument('--ask')
    pick.add_argument('--classify',type=Path)
    args=cli.parse_args()
    try:
        if args.ask is not None:
            result=ask(args.ask)
        else:
            from .batch import classify
            path=args.classify
            if path.is_symlink() or not path.is_file() or path.stat().st_size>100000:
                cli.error("Expected a regular JSON file under 100 kB")
            result=classify(json.loads(path.read_text(encoding='utf8')))
    except (ValueError,OSError,RecursionError) as exc:
        cli.error(str(exc))
    print(json.dumps(result,indent=2,ensure_ascii=False))


if __name__=='__main__':
    main()
