# English submission verification

These checks were run on the English submission files before publication. The environment used Windows, Python 3.13, the locked project dependencies, and local Ollama with Qwen3 4B.

| Check | Result |
| --- | --- |
| Automated software suite | 57 tests passed. |
| Streamlit smoke test | Local model response, source selection, and missing-legislation state passed with loopback-only networking. |
| Corpus rebuild | The two scripts reproduced the committed indexes containing 61 and 14 provisions. |
| Baseline runner with the Extended profile | All ten response states matched the expected states. All nine cases specifying reference provisions retained them, and no generation errors occurred. |

The baseline runner checks states and passage availability. The case-level assessments reported in Chapter 5 are from the separate archived evaluations described in the [evidence index](README.md).
