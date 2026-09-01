# fig3_v13_system — panel g repriced with the system-correct energy model

`fig3_v13_system.py` is `fig3_v12_payoff.py` with **only the panel-g pricing
changed** (panels a–f untouched, 3-capture d–f as published). Run with
`python3 -O` (the inherited v12 asserts pin the previous constants).

Changes, all in panel g:

1. **Inner-product fee**: `N_ADC, N_DIG = 6, 8` → `2, 4` — single capture
   (I/Q once; the ×3 was the characterization repeat protocol, see
   `single_capture_variant/`) and one complex calibration gain instead of
   the benchmark paper's FFT constant. Triangles move 1.47 → 0.98 and
   0.59 → 0.56 fJ/realMAC (72× / 126× vs H100).
2. **CNN overlay fee is per-layer**: per answer, 2·n_b/K conversions +
   2·n_b·log₂(n_b)/K FFT ops (n_b = K+4 guard-inclusive band bins) +
   12 post-processing ops (|y|, Rice debias, gain, BN, ReLU, pool,
   max-norm). Layer circles at 86.6 / 8.4 / 5.0 / 51.7 fJ; the star
   (whole-network total energy ÷ total MACs, at N_eff = MACs/(4·answers)
   ≈ 228) at 28.7 fJ/realMAC — 2.4× below H100.
3. **CNN family curve** `e_CNN(N) = e1 + fee̅/(4N)` with the
   answer-weighted mean fee (25.9 pJ); passes through the star exactly by
   construction; drawn over the CNN's own range (N ≤ 4000). Its asymptote
   sits 2.4 dB below the inner-product e1 line — real, not an error:
   1.6 dB quieter radio (−65 vs −63.4 dBm) × 0.8 dB denser airtime
   (K-reuse packing, no pilot symbols).
4. Compact annotations (the "n× vs H100" line only, adjacent to each mark).

Derivation, symbol definitions, audit (31 checks incl. the npz-sourced
powers and the 117.55-ns airtime identity): `QPG-MIT/MIWEN_Mingran` @
`handoff/rung3-session`, `analysis/energy_model_system.py` and
`analysis/energy_model_system.pdf`.
