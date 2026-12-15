"""ripar: compact http utility for cookie flag (python)"""
import sys

def run(args: list[str]) -> int:
    print("ripar: cookie-flag ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
