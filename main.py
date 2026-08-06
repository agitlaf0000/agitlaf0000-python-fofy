#!/usr/bin/env python3
"""agitlaf0000-python-fofy."""
import sys,argparse
from utils import timestamp
def main():
    p=argparse.ArgumentParser(description="agitlaf0000-python-fofy")
    p.add_argument("--version",action="version",version="1.0.0")
    p.add_argument("-v","--verbose",action="store_true")
    a=p.parse_args()
    if a.verbose:print(f"[{timestamp()}] agitlaf0000-python-fofy v1.0.0")
    print(f"Hello from agitlaf0000-python-fofy!")
    return 0
if __name__=="__main__":sys.exit(main())
