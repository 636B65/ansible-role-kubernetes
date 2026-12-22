#!/usr/bin/env python3
"""Stand-in for the cluster commands in tests/commands.yml.

Installed under each command's name; logs every call as one JSON line.
"""

import json
import os
from pathlib import Path
import sys

name = Path(sys.argv[0]).name
args = sys.argv[1:]
stdin = sys.stdin.read() if "-" in args else ""
with open(os.environ["MOCK_LOG"], "a") as log:
    log.write(json.dumps({"command": " ".join([name, *args]), "stdin": stdin}) + "\n")

if name == "kubectl":
    args = args[2:]
    if os.environ.get("MOCK_API_DOWN"):
        sys.exit("The connection to the server 192.0.2.10:8443 was refused")
    if args[0] == "version":
        print(json.dumps({"serverVersion": {"gitVersion": "v1.36.7"}}))
    elif args[:2] == ["get", "node"] and args[-1] == "json":
        print(json.dumps({
            "metadata": {"annotations": {}, "resourceVersion": "1"},
            "spec": {},
            "status": {"nodeInfo": {"kubeletVersion": "v1.36.7"}},
        }))
    elif args[:2] == ["get", "daemonset"]:
        print("quay.io/cilium/cilium:v1.20.5")
elif name == "helm" and args[0] == "list":
    print("[]")
