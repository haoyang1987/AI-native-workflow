# Video Studio

Render a self-contained playable locally with Node, Chrome and the pinned macOS FFmpeg tools. Both passes receive identical HTML bytes and start fresh browser profiles. Chrome opens a file URL and communicates through inherited pipes.

```sh
video-studio render tools/examples/k2-007p01/dist/index.html renders/k2-007p01-4x5.mp4 \
  --seed 7001 --rig 4:5 --edl tools/packages/video-studio/edits/k2-007p01-30s.json --repeat
video-studio render tools/examples/k2-007p01/dist/index.html renders/k2-007p01-9x16.mp4 \
  --seed 7001 --rig 9:16 --edl tools/packages/video-studio/edits/k2-007p01-30s.json --repeat
```

Every output frame comes from one fixed simulation tick. Edit intervals count elapsed ticks as `[start, end)`. For example, `[0,214]` retains the first 214 rendered frames. Skipped ticks still execute all gameplay. The included cut retains all seven pickups, boss healing/mutation, squad wipe and a second of CTA for seed 7001. It cuts the corresponding 48 kHz PCM at 800 stereo samples per frame, applying 4 ms fades at the cuts.

Only capture mode reads GPU pixels. The exporter resolves the source canvas, converts to limited-range BT.709 NV12 on the GPU, and reads four GPU transfer buffers at a time. Workers compress lossless inter-frame word deltas for the debugger pipe. Batches enter the encoder in tick order. The macOS encoder receives the decoded raw frames on stdin. A second isolated instance renders the source stereo track concurrently. Both instances must agree on the final state and full audio event log. The exporter meters and normalizes decoded AAC, then uses the MP4 edit list to trim encoder padding to the original sample count.

The JSON beside the master records each wall time, input/game-state hashes, capture/encode stage timings, decoded stream metrics and both frame MD5 list hashes. QA decodes both independent outputs. Black frames and freezes of at least 500 ms are reported. Per-frame MD5s are kept beside each MP4. A normal single render runs five technical checks. The sixth check requires `--repeat`. The independent 15-second throughput target is reported for each encode.
