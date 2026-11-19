# MSS PMO as a Service

Millenium Software Solutions Inc. · SBA-certified WOSB · UEI PBHZJYJ1M8P2 · CAGE 36LY5 · mss2000.ai

The MSS PMO Assistant turns an uploaded SOW or PWS into a ready-to-run PMO engagement: roadmap, SDLC, lifecycle management diagram, phase-by-phase directions with RACI, SLA matrix, obligations register, and every template pre-filled for Phases 1–5. AI runs locally inside the client's environment, uses only public information from outside, and a named analyst signs every AI-drafted item. The client decides.

## What is in this repository

| Folder | Contents |
| --- | --- |
| `website/` | Static website (no build step): home, free assessment request, SOW upload, and results pages for the two sample runs |
| `engagements/xyz-ebs-oci-sow/` | Run 1 — XYZ Oracle EBS and APEX migration to OCI: overview outputs + Phase 1–5 folders (66 files) |
| `engagements/va-ehrm-idiq-pws/` | Run 2 — VA EHRM IDIQ PWS (Mod P00008), agency-side oversight PMO (58 files) |
| `masters/sow-driven-outputs/` | Generic master versions of the six outputs the product fills from any SOW |
| `templates/master-library/` | The MSS master template library, by phase (0–5) |
| `generator/` | Python that builds the outputs, the website export and the demo video |
| `media/` | `MSS_PMO_Assistant_Demo.mp4` (1 min 32 s) |

## Run the website locally

```bash
cd website
python3 -m http.server 8000
# open http://localhost:8000
```

Or open `website/index.html` directly in a browser.

The upload form is a design prototype: it does not process files yet. "Generate my engagement plan" opens the XYZ sample results; both results pages have a "Sample runs" switcher.

## Regenerate the outputs

```bash
pip install python-docx openpyxl matplotlib
cd generator
python3 xyz_build.py      # Run 1
python3 va_build.py       # Run 2
python3 master_build.py   # generic masters
```

The scripts currently use absolute working paths from the build environment (`/home/claude/...`); update `MASTERS` in `common.py` and the `OUT` paths in each build script to point at this repository before running.

## Design documents

- Product design — SOW/PWS-driven lifecycle: https://claude.ai/artifact/NPTU6frwSU5E2ZQuKsMRd8
- Demo run — XYZ engagement package: https://claude.ai/artifact/UdkWq1p2n8PZBrRCHgQC5G
- Website design canvas: https://claude.ai/artifact/XB6unSgzt5xgVeeig72cDm

## Not included

Source SOW and PWS files are not committed. Add them under `inputs/` only if the repository stays private and the documents are cleared for storage here.
