from rpcutil import rpc

PERMIT2 = "0x000000000022D473030F116dDEE9F6B43aC78BA3"
CHAINS = {
    "ethereum": ("https://ethereum-rpc.publicnode.com", 1),
    "base": ("https://mainnet.base.org", 8453),
    "avalanche_c": ("https://api.avax.network/ext/bc/C/rpc", 43114),
    "rayls": ("https://mainnet-rpc.rayls.com", 72957),
}

codes = {}
for name, (url, cid) in CHAINS.items():
    res, err = rpc(url, "eth_getCode", [PERMIT2, "latest"])
    if err or not res or res == "0x":
        print(f"{name:12} no code or error: {err}")
        continue
    codes[name] = res[2:]
    has_id = cid.to_bytes(32, "big").hex() in res[2:]
    print(f"{name:12} {len(res[2:])//2} bytes, 32-byte chain ID {cid} inside code: {has_id}")

ref = codes.get("ethereum")
for name, code in codes.items():
    if name == "ethereum" or ref is None or len(code) != len(ref):
        continue
    offs = [i // 2 for i in range(0, len(code), 2) if code[i:i+2] != ref[i:i+2]]
    print(f"{name:12} differs from ethereum in {len(offs)} bytes; offsets {offs[:5]} ... {offs[-5:]}")