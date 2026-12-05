import json, sys

def keys(path):
    with open(path) as f:
        return set(json.load(f)["latest_block"].keys())

eth, other = keys(sys.argv[1]), keys(sys.argv[2])
print("extra vs ethereum:", len(other - eth), sorted(other - eth))
print("missing vs ethereum:", len(eth - other), sorted(eth - other))