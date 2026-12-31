# Integration validation

Python 3.12 on Windows. SDK baseline 0fedd0ea3a, product f5dc898, optimization 4eb291c, Peagen 4e3515f. Counts below describe separate checks with overlapping coverage and should not be summed.

| Phase | Evidence |
|---|---|
| 1. Optimizers | 7 focused tests passed. Existing IOptimizer and OptimizerBase unchanged. Typed decision interface and bridge added. |
| 2. Contracts | 39 module imports and 4 focused tests passed. Values, envelope, SDK serialization and batch paths included. |
| 3. Scoring | 71 provider packages, 308 tests passed. Retained master JS units and legacy bits, separated numeric convergence from routing. |
| 4. Population | 45 packages, 166 tests passed. 118 registered implementations across 116 provider packages. Four decision policies by two engines by five mutation strategies passed all 40 combinations. |
| 5. Wheel environment | 128 SDK wheels, dependency check on 153 installed packages, 121 README checks. 121 separate test invocations in a shared clean wheel environment yielded 1,512 passes plus one Windows junction test passed separately outside the sandbox, 7 skips and one expected failure. 64 framework tests passed. Registry verification and positive and negative typing probes passed. |
| 6. Downstream | Five skill tests, five profiles with no optimization or Peagen dependency. 75 standalone tests. 183 historical file hashes, 9,576 historical responses and 2,688 five-generation pilot responses matched. |
| 7. Local Peagen | Four driver tests plus one six-model interruption and replay test passed using the Peagen wheel in a separate target directory. Exact agreement across 36 checkpoints. The optional integration test skips in standalone mode. |

See the sibling brachylogy-optimization repository's benchmarks/PARITY.md for the replay commands and scope. No live model inference, distributed gateway verification or release is implied.

## Follow-up validation

The shared suites now run from the installed swarmauri_tests_support pytest plugin. All 41 participating packages passed in separate Python 3.12 environments with 933 test executions including repeated shared tests. The 16 matrix participants each collected all 40 combinations. Both engines continued after incompatible parents and reported an unavailable convergence slope until two observations were present. The SDK architecture and catalog checks passed.
