<p align="center"><img src="https://raw.githubusercontent.com/open-orbit/orbit/main/docs/brand/orbit-logo.png" width="360" alt="Open ORBIT logo"></p>

# ORBIT example projects

Redistributable original synthetic construction examples. Each case has a wire
version and immutable file hashes in [examples.json](examples.json).

| Case | Content | Use |
| --- | --- | --- |
| [Staging](cases/staging) | Released Staging Exchange example | Validate or inspect with either SDK or the standalone validator |
| [Source interchange](cases/source-interchange) | IFC placement, synthetic P6 XER tables, RFC 7946 control, and a precomputed viewer layer | Try the three read-only adapters, validate projected position and lag mapping, then inspect the layer in CesiumJS |
| [Planning](cases/planning) | Draft composed twin, candidate work windows, expected findings and proposal | Exercise constraint, semantic search and MCP clients with a reproducible result |

`python tools/check.py` verifies the inventory and SHA-256 hashes. The canonical
[Schemas](https://github.com/open-orbit/orbit/tree/main/schemas) define the wire
contracts. The XER fixture isolates the tabular inputs read by the adapter.
The public Phase 1 benchmark inputs remain linked from the canonical repository
and are separate from these redistributable cases.
