# Reproduce the lab

Use Linux x86-64 with Python 3.12 and Node.js 24. From a fresh checkout run

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-cpu.txt
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
node --test
python -m rig --classify docs/example.json
```

## Rebuild from the UCI source

Run on a separate branch. Only preparation needs network access after installation. Derived files in web and docs will change. The CPU seed and group split are fixed. Floating-point kernels can produce small differences across platforms.

```sh
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
python -m rig.prepare
python -m rig.warehouse
python -m rig.audit
python -m rig.train
python -m rig.evaluate
python -m rig.replay
python -m rig.example
cp work/network.safetensors work/scale.npz model/
cp work/history.json docs/
python -m rig.stress
python -m unittest discover -s tests -v
node --test
```

Check [sensor summaries](panels.json) and verify that the test partition contains 435,120 sensor-seconds. The release includes arrays and weights for local classification. The raw archive, intermediate Parquet and working directory remain excluded. Recheck all documented metrics before publishing new models.

## MCP

Install the dependencies above. Configure an MCP client to start the local Python interpreter with an absolute script path. The client supplies no equipment or filesystem credentials.

```json
{"mcpServers":{"rigsift":{"command":"/opt/RigSift/.venv/bin/python","args":["/opt/RigSift/server.py"]}}}
```

- inspect_cycle accepts a held-out ID such as 211.
- compare_models accepts cooler, valve, pump or accumulator.
- review_queue accepts a component, a threshold from 0 to 1 and a limit from 1 to 50.
- ask_lab accepts short commands such as «أداء الصمام» or “review pump”. It uses a rule-based Arabic and English router.

The MCP server can only inspect the public release. Custom readings go through the local CLI.
