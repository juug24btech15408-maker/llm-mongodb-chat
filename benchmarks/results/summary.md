# Benchmark Summary

CPU: Intel64 Family 6 Model 183 Stepping 1, GenuineIntel
GPU: NVIDIA GeForce RTX 4060 Laptop GPU, 8188 MiB, 610.91
Ollama: ollama version is 0.20.7

## Ollama process check
`ollama ps`: NAME           ID              SIZE      PROCESSOR    CONTEXT    UNTIL              
llama3.1:8b    46e0c10c039e    5.5 GB    100% GPU     4096       4 minutes from now

## Model comparison
| Model | Mean latency (ms) | Mean tokens/sec |
|---|---:|---:|
| llama3.1:8b | 5896.20 | 23.69 |
| llama3.2:1b | 4033.57 | 38.21 |
| llama3.2:3b | 3768.35 | 28.40 |

All values were measured by running the benchmark on this machine. GitHub Models was skipped because the service was retired in 2026.