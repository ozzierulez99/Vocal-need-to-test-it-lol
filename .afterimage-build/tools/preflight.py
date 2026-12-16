import json, sys
sys.path.insert(0, "tools")
from pathlib import Path
from mcpclient import SerumMCP, WS
from serum_mcp.preset.packer import unpack_file
from serum_mcp.preset.introspect import extract_spec

ev = WS / "evidence" / "preflight"; ev.mkdir(parents=True, exist_ok=True)
m = SerumMCP()
(ev / "server_info.json").write_text(json.dumps({"server": m.server_info.model_dump(), "tools": {n: t.inputSchema for n, t in m.tools.items()}}, indent=1, default=str))
ok, lp = m.call("list_parameters"); (ev / "list_parameters.json").write_text(lp); print("list_parameters", ok, len(lp))
ok, fr = m.call("find_reference_presets", {"query": "pad"}); print("find_reference_presets", ok, fr[:300])
spec = {"name": "PREFLIGHT Init Roundtrip", "description": "init fixture round trip"}
ok, out = m.call("generate_preset", {"spec": spec, "subfolder": "_preflight"}); print("gen init", ok, out)
p = out.splitlines()[0]
ok, d = m.call("describe_preset", {"preset_path": p}); (ev / "init_describe.txt").write_text(d); print(d[:1500])
spec2 = {"name": "PREFLIGHT Delay Bool", "description": "delay bool test",
         "fx_chain": [{"type": "FXDelay", "wet": 100, "params": {"kParamTimeL": 0.25, "kParamTimeR": 0.31, "kParamBeatSync": False, "kParamFeedback": 60}}]}
ok, out2 = m.call("generate_preset", {"spec": spec2, "subfolder": "_preflight"}); print("gen delay", ok, out2)
if ok:
    pre = unpack_file(out2.splitlines()[0])
    def find(o, path=""):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "kParamBeatSync" or k in ("kParamTimeL", "kParamTimeR"): print(" raw", path + "/" + str(k), repr(v), type(v).__name__)
                find(v, path + "/" + str(k))
        elif isinstance(o, list):
            for i, v in enumerate(o): find(v, f"{path}[{i}]")
    find(pre.data)
m.close()
