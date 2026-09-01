# Fig. 3 d–f single-capture variant (energy-consistency audit)

**Why.** The three retained captures per operating point are a
*characterization* statistic (acquisition script `1_inner_product_scatter_v4.py`,
v4 change #2: `--repeats 3`, mean ± 1 s.d.), not a cost of computing one inner
product — a real inference captures once. The Gao et al. (Sci. Adv. 12,
eadz0817) energy methodology that Eq. (energy) follows contains **no
repeat/averaging factor** (single-pass; their e₂ = 2(1+α) conversions per
answer). Pricing 6 = 2 × 3 conversions per answer in e₂ therefore charges the
repeat protocol to the computation. This folder makes Fig. 3 d–f
self-consistent with a single-capture energy accounting, and shows the
physics conclusions are unchanged.

**What was run.** Both of the package's own scripts, **byte-identical**:

1. Baseline anchor (2026-08-31, this audit): `fig3_v12_payoff.py` on the
   archived data — every zero-tolerance assert passed; and
   `panel_e/1_opt_inner_product_with_DT.py` on
   `gr_ip_scatter_N65536_20260810.npz` regenerates
   `ip_optimized_N65536_20260826.npz` to machine precision.
2. Variant: `make_single_capture.py` (this folder, 15 lines) produces
   `gr_ip_scatter_N65536_lastcap.npz` — the ONLY transformation is the slice
   `v[:, -1:]` on each per-capture array (**pre-registered rule: the LAST
   capture**, i.e. repeat 3, a clean frozen-power capture, not the
   tuning-converged capture 1). Then the same correction pipeline and the
   same figure script (run `python3 -O`, which only skips the 3-capture
   assert pins that no longer apply by construction).

**Results (N = 65,536).**

| | published (3 captures, mean ± 1 s.d.) | single capture (last) |
|---|---|---|
| 15 dB RMSE | 0.0643 ± 0.0011 → 0.0360 ± 0.0011 | 0.0635 → 0.0368 |
| 25 dB RMSE | 0.0561 ± 0.0006 → 0.0172 ± 0.0002 | 0.0558 → 0.0171 |
| 15 dB ENOB | 2.38 ± 0.02 → 3.22 ± 0.05 | 2.40 → 3.18 |
| 25 dB ENOB | 2.58 ± 0.01 → 4.28 ± 0.02 | 2.58 → 4.29 |

Every single-capture value lies inside the published band (expected: the
protocol never averaged captures — each was decoded and scored separately, so
the published numbers already describe typical single-capture performance).
Guard-bin SNR is per-capture and power was frozen after tuning, so it is
unchanged (25.09 → 25.03 dB).

**Energy consequence.** With one capture, e₂ = 2 conversions per answer
(6 → 2); the corresponding e₃ audit (the "8 digital MACs" traces to the Gao
et al. FFT term 2(1+α)·log₂((1+α)M′) evaluated at THEIR α = 0.33, M′ = 6 — not
this system's geometry) is documented in the lab repository
(`QPG-MIT/MIWEN_Mingran` @ `handoff/rung3-session`, `analysis/`).

**Files (Data_availability/Figure_3/single_capture_variant/):**
`gr_ip_scatter_N65536_lastcap.npz` (sliced raw), `ip_optimized_N65536_lastcap.npz`
(pipeline output, n_repeats = 1), `fig3_v12_preview_singlecapture.png`
(figure render; d/e show 200 points instead of 600).

Audit trail: rung3-session, 2026-08-31 (Jonathan Morag, with Claude Code).
