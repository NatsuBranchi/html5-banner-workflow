# Verdelume Limone: runnable HTML5 banner sample

This is one fictional banner campaign in three placement sizes. The product framing changes by size; compare the exported HTML in a real browser rather than a static mock-up.

| Size | Offline preview |
| --- | --- |
| 300 × 250 | [Preview HTML](300x250/) |
| 300 × 600 | [Preview HTML](300x600/) |
| 728 × 90 | [Preview HTML](728x90/) |

From the repository root, run the verifier first:

```sh
python demo/verify_demo.py
```

Then start the local server. It stays running until you press Ctrl+C:

```sh
python -m http.server 8766
```

Open `http://localhost:8766/demo/` for the preview links at their intended sizes. The offline preview preserves the original composition and timing, removes the remote font fetch, and disables the click exit. The [original demo archives](exports/) are unchanged and request Google Fonts when their HTML is opened; their clickTag is blank.

The verifier checks dimensions, archive entries, byte size and the separation between offline preview and demo archive. It does not measure first-readable CTA time, visual quality or platform acceptance. This is separate from the ORDITO browser timing example in the main README. No campaign was run or platform-certified.
