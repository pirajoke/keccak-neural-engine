# Strict run on physical Apple M5 Pro, 28 December 2026

**Verdict: NOT DEMONSTRATED.** The Neural Engine executed one Core ML segment in every traced call.
The trace does not show that this segment contains every computational operation of all 24 rounds.

```sh
bash run.sh --out "$HOME/keccak-strict-01" --profile strict --trace-scope all --seed 20261230
```

The run also passed `--venv` (the kit's locked environment) and `--device-tag` (the pilot tag).

## Conditions

- Same kit as the pilots: source `b72f882d`, probe SHA-256 `cd07390f6e1a61ccbc699a6b04c4d3fd626551dd666ff5ecee4491ea2850946b`
- **On battery (88% at the start), not AC as requested.** Low-power mode was off, with no thermal warning before the run.
- Ordinary desktop use, with other applications open
- Run ID: [`fafb67bf`](fafb67bf35044af0a4985995762a1e88/)

## Results

All three cells passed exactness and 72/72 Swift predictions. The launcher and all eight recordings exited with 0.

| Cell (CPU+NE) | Untraced median | Traced calls | Neural Engine prediction intervals | GPU intervals from the probe |
|---|---:|---:|---:|---:|
| W8 | 240 us | 32 | 32 | 0 |
| V32 | 309 us | 32 | 32 | 0 |

- The intervals come from the `ane-hw-intervals` table of the Core ML trace and are labelled `model_main__Op0_AneInference Prediction`.
- For both models, one constant clock offset places each interval inside its own call. Shifting the pairing by one or two calls does not fit.
- The median interval is 133 us for W8 and 194 us for V32.
- Core ML's plan prefers the Neural Engine for 480/480 operations in both models. This is a plan, not execution evidence.
- GPU control: 32 GPU intervals from the probe for 32 calls. The CPU control was recorded with Time Profiler.

## What is missing

1. **Operation coverage.** The trace shows one opaque segment, with no mapping to the 480 operations or 24 rounds.
2. **Process attribution.** `ane-hw-intervals` has no process column. The link to the probe rests on the label, count and timing.
3. **Clock alignment.** The offset was fitted, not measured. The recorder exported no `coreml-os-signpost` rows.
4. **A positive Neural Engine control.** Core ML planned the Control model on the CPU, so it does not calibrate Neural Engine events.
5. **A combined template.** None was available, so CPU, GPU and Neural Engine evidence comes from separate recordings.
6. **CPU exclusion.** Time Profiler samples are too sparse to rule out short CPU computation inside a call.
7. **Independent review.** This analysis has not been independently reviewed.

## Raw traces

[`m5-pro-strict-01-raw-traces.7z`](m5-pro-strict-01-raw-traces.7z) holds the complete, unmodified run directory: all eight `.trace` bundles, table exports, logs, compiled models and a SHA-256 list.
It is encrypted with AES-256, including file names. Ask the fork owner for the password.
The traces contain identifying details of the Mac and other running applications. Please do not republish the contents.

Archive SHA-256: `82605ee834f3d7f26f4ef85170ad798e2b4cbc4fd032d8829a9820d56223feea`
