#!/usr/bin/env python3
"""Minimal local kubectl stand-in for the upgrade resumption test."""

import json
import os
from pathlib import Path
import sys

state_file = Path(os.environ["MOCK_NODE_STATE"])
state = json.loads(state_file.read_text())
assert sys.argv[1] == "--kubeconfig"
args = sys.argv[3:]
if args == ["version", "--output", "json"]:
    print(json.dumps({"serverVersion": {"gitVersion": "v1.36.7"}}))
elif args[:2] == ["get", "node"]:
    assert args[3] == "--output"
    if args[4] == "json":
        print(json.dumps(state))
    elif args[4].startswith("jsonpath="):
        print(state["status"]["nodeInfo"]["kubeletVersion"] + " True")
    else:
        sys.exit(f"Unexpected output argument: {args}")
elif args[:2] == ["patch", "node"]:
    assert args[3:5] == ["--type=merge", "--patch"]
    patch = json.loads(args[5])
    assert patch["metadata"]["resourceVersion"] == state["metadata"]["resourceVersion"]
    for key, value in patch["metadata"]["annotations"].items():
        if value is None:
            del state["metadata"]["annotations"][key]
        else:
            state["metadata"]["annotations"][key] = value
    state["spec"].update(patch["spec"])
    state["metadata"]["resourceVersion"] = str(int(state["metadata"]["resourceVersion"]) + 1)
    state_file.write_text(json.dumps(state))
else:
    sys.exit(f"Unexpected arguments: {args}")
