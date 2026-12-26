# atomi.C — Master Engineering & Systems Programming Roadmap

## Project Vision
**atomi.C** is a zero-dependency Ahead-of-Time (AOT) Neural Network Compiler written in **C++20** that compiles binary model weights (`.atomic`) into a single, dependency-free **C99** source file (`model.c`) optimized for bare-metal CPUs and microcontrollers.

* **Core Goal:** Learn real-world systems software engineering (binary serialization, compiler IRs, memory arena allocation, cache tiling, SIMD intrinsics, and quantization) from scratch.
* **CLI Contract (Consistent across all versions):**
  ```bash
  ./atomic model.atomic -o model.c
  gcc -O3 -march=native main.c model.c -o app
  ```

---

## Complete Version Schedule (v0.1 → v1.0)

### v0.1 — The Skeleton (Weeks 1–2) | *Status: IN PROGRESS*
* **Systems Concepts Learned:** Binary file formats, struct byte-alignment (`#pragma pack`), file I/O streams, Intermediate Representation (IR), and source-to-source code generation.
* **Deliverables:**
  1. `include/atomic/format.hpp`: 16-byte binary header (`ATMC`) & layer descriptors.
  2. `python/export.py`: Zero-dependency Python exporter packing weights into `.atomic`.
  3. `include/atomic/ir.hpp` & `src/parser.cpp`: Loads `.atomic` binary into C++20 IR structs.
  4. `include/atomic/codegen.hpp` & `src/codegen.cpp`: Emits valid, naive C99 inference loops (`Linear`, `ReLU`).
  5. `src/main.cpp` & `examples/mnist_mlp/`: End-to-end working XOR and MNIST MLP demo.

### v0.2 — Usable MVP & Hardware Acceleration (Weeks 3–4)
* **Systems Concepts Learned:** Zero-`malloc` static memory management, liveness analysis, operator fusion (register reuse), CPU cache hierarchy, and SIMD vector intrinsics.
* **Deliverables:**
  1. `src/optimizer/arena_planner.cpp`: Calculates exact peak scratchpad RAM and assigns overlapping byte offsets inside a single static `uint8_t arena[]` buffer.
  2. `src/optimizer/fuse_ops.cpp`: Fuses `Conv2D + BatchNorm + ReLU` into single loops to eliminate intermediate RAM writes.
  3. `src/codegen/simd_kernels.hpp`: Emits explicit `#ifdef __AVX2__` (x86) and `#ifdef __ARM_NEON` (ARM) intrinsics with clean scalar C99 fallbacks.
  4. **Milestone:** First public usable release supporting real CNNs (e.g., MobileNetV1 / Keyword Spotting).

### v0.3 — Edge Quantization & Public Launch (Weeks 5–6)
* **Systems Concepts Learned:** Fixed-point arithmetic, INT8 symmetric/asymmetric quantization, bit-level data packing, benchmarking GFLOPS, and memory bandwidth analysis.
* **Deliverables:**
  1. `src/optimizer/quantize_int8.cpp`: Compiles FP32 weights into INT8 with precomputed fixed-point scale multipliers (4x smaller Flash/RAM).
  2. `src/codegen/cmsis_kernels.hpp`: ARM Cortex-M microcontroller intrinsics (`__SMLAD`).
  3. `benchmarks/`: Automated latency, peak RAM, and GFLOPS benchmark suite vs. naive C and ONNX Runtime.
  4. `ARCHITECTURE.md`: Deep-dive technical documentation for systems recruiters.

### v0.4 — Transformers & Micro-LLMs (Weeks 7–8)
* **Systems Concepts Learned:** Static KV-cache ring buffers, 4-bit nibble packing (2 weights per byte), and transcendental math approximations (`exp`, `rsqrt`) in pure C.
* **Deliverables:**
  1. IR & codegen support for `MatMul`, `LayerNorm`, `GELU`, `Softmax`, and `RoPE`.
  2. `src/optimizer/pack_int4.cpp`: Block-wise INT4 weight quantization and bit-unpacking kernels.
  3. `examples/stories_15m_llm/`: Compiles a working Transformer language model (Stories-15M / Whisper-tiny) into a single `.c` file.

### v1.0 — Production Compiler & Auto-Tuner (Weeks 9–10+)
* **Systems Concepts Learned:** Wire-protocol parsing (Protobuf/ONNX without external libs), empirical hardware auto-tuning for L1/L2 cache sizes, and thread-level parallelism.
* **Deliverables:**
  1. `src/frontend/onnx_parser.cpp`: Zero-dependency ONNX binary reader.
  2. `src/autotuner/tile_search.cpp`: Micro-benchmarks matrix tile sizes on the host CPU to pick optimal L1/L2 cache blocking factors.
  3. Optional OpenMP multi-threading emission (`--threads N`).
