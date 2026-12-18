# HTML5 Banner Workflow

A creative QA workflow for animated display ads. Open one campaign in three sizes, then see how a browser timing check caught a late call to action in a separate campaign.

[Start with the runnable Verdelume demo](demo/) · [Read the ZIP verifier](demo/verify_demo.py) · [See the ORDITO timing comparison](#ordito--separate-qa-case)

[Watch the 6-second FUCINA vertical demo](media/fucina-vertical-demo.mp4) · [Read the separate ORDITO timing comparison](#ordito--separate-qa-case)

[![Final frame of the FUCINA Duo 300×600 layout: hammered copper teapot, headline and CTA.](media/fucina-poster.webp)](media/fucina-vertical-demo.mp4)

## FUCINA Duo · recorded example

The copper teapot is the focal point. The vertical composition gives the product room, then brings in the CTA while the frame settles. The clip is a browser recording of the local HTML export for the 300×600 creative; the surrounding video frame is for presentation, not an ad placement. FUCINA is a fictional concept.

The workflow separates art direction, per-size layout, build, and browser validation. I use AI-assisted image and creative workflows where appropriate and check the actual deliverable rather than grading a still or a mock-up.

## What I changed in the workflow

The first ORDITO export passed the existing browser checks even though its CTA arrived at 3.0 s. The photo layout was not running the timing check. I made the production requirement explicit in two places: put timings in the brief, and run the same browser check on the exported HTML regardless of photo layout.

- **Design target:** readable CTA by 1.5 s. A result between 1.5 and 2.0 s still passes the technical gate but needs review.
- **Hard gate:** fail if the CTA appears after 2.0 s. Sample at 100 ms intervals. Compare the original and revised exports with the same check.
- **Human review:** a pass does not prove that the visual idea or product is clear at actual banner size. Review the opening and final frame at 1×.

## ORDITO · separate QA case

| Portfolio build | First readable CTA |
| --- | ---: |
| Initial export | 3.0 s |
| Revised export | 1.4 s |

The recorded QA report found the same times at a 100 ms sample interval in all three formats: 300×250, 300×600 and 728×90. The improvement is a local timing check, not a conversion result. This case is separate from the FUCINA clip above.

**Scope:** portfolio evidence only. No generator, ad account, raw source images or client campaign data are distributed here. The project records the FUCINA product photograph as sourced from Unsplash. The creative was tested locally and was not approved or run by Google Ads.
