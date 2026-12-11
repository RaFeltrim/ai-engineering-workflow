# External Skills Catalog — Ecosystem Map (Dec 2026)

A vetted map of third-party agent skills circulating in the Antigravity/Claude
ecosystem, and how each one relates to this workflow. Mapped 2026-12-11 from a
public curation post ("30 Antigravity Skills for 2027", CodeHype, Instagram,
2026-12-10) — which actually lists **40 skills** (5 categories × 8).

## Read this first

- These are **Claude Skills (SKILL.md format) repackaged under the Antigravity
  name**, not Antigravity-native skills and not original work of the curator.
  The source slides themselves say "Claude skills".
- Provenance, verified 2026-12-11 against public sources:

  | Entries | Original source | License | Vendoring into this MIT plugin |
  | :--- | :--- | :--- | :--- |
  | FrontendDesign, WebappTesting, MCPbuilder, SkillCreator, CanvasDesign, WebArtifactBuilder, SlackGIFCreator | `anthropics/skills` (official) | Apache-2.0 per skill | OK with license notice retained |
  | StaticAnalysis, SharpEdges, DifferentialReview, VariantAnalysis, FPCheck, InsecureDefaults, Supply Chain Risk Auditor | `trailofbits/skills` | **CC-BY-SA-4.0** | **No** — share-alike; reference/link or reimplement the pattern, do not copy |
  | Superpowers | `obra/superpowers` (Jesse Vincent) | MIT | OK with copyright notice |
  | GetShitDone | `gsd-build/get-shit-done` → now `open-gsd/gsd-core` | not verified | Verify before any use |
  | Remaining entries (Marketing, Video Editing, UI/UXProMax, ExpoSkills, iOSsimulator, ffufWebFuzzing, shadcn/ui, WebAssetGenerator, UIAnimation, FrontendSlides, Playwright) | not verified | not verified | Verify source + license first |
- Adoption rules for this repo:
  1. Import only from the original source repository, never from a curation post.
  2. Check the license; this plugin is MIT — do not vendor incompatible code.
  3. Vet like any dependency: read the SKILL.md, check scripts/hooks it runs,
     pin a version. A skill is executable instruction surface, not just docs.
  4. Prefer adopting the *pattern* into our own skills over vendoring wholesale
     when it overlaps the 6-phase lifecycle.

## Relevance to this workflow

- **High** — Vibe Coding, Security, UI Design: they map to the orchestrator
  workflow, the verification/QA gates, and clean UI delivery.
- **Overlap with bundled skills** — Superpowers/GSD overlap
  `workflow-bootstrap` + `swarm-orchestrator` phases; skill-creator is the
  meta-skill for authoring our own; Playwright/WebappTesting complement the
  gate-verifier agent with real-browser evidence.
- **Lower priority here** — Marketing and Video Editing: useful for product
  work, out of scope for this boilerplate's core.

## The map

### Vibe Coding

| Skill | Advertised function |
| :--- | :--- |
| Superpowers | Plans, tests and debugs like a senior dev |
| GetShitDone | Spec-driven coding that stays on track |
| WebappTesting | Tests web app UI with Playwright |
| Playwright | Automates browsers like a real user |
| MCPbuilder | Connects the agent to any API or tool (MCP) |
| ExpoSkills | Official skills for React Native apps |
| SkillCreator | Builds custom skills |
| iOSsimulator | Builds and tests iOS apps automatically |

### Security

| Skill | Advertised function |
| :--- | :--- |
| StaticAnalysis | Scans code with CodeQL and Semgrep |
| SharpEdges | Spots dangerous APIs and configs |
| DifferentialReview | Security-checks every code change |
| ffufWebFuzzing | Finds hidden endpoints in web apps |
| VariantAnalysis | Finds bugs similar to known ones |
| FPCheck | Verifies whether a found bug is real |
| Supply Chain Risk Auditor | Flags risky npm/PyPI packages |
| InsecureDefaults | Catches unsafe default settings |

### UI Design

| Skill | Advertised function |
| :--- | :--- |
| FrontendDesign | Bold UI with no generic AI look |
| UI/UXProMax | Styles, palettes and fonts for any stack |
| shadcn/ui | Keeps shadcn components consistent |
| WebArtifactBuilder | Builds React + Tailwind mini apps |
| CanvasDesign | Creates posters and art as PNG or PDF |
| WebAssetGenerator | Favicons, app icons and OG images |
| UIAnimation | Adds smooth motion to the UI |
| FrontendSlides | Creates animated HTML presentations |

### Marketing

| Skill | Advertised function |
| :--- | :--- |
| Copywriting | Landing page copy that converts |
| ContentStrategy | Plans what content to create and why |
| SEOAudit | Finds SEO issues with a fix-first plan |
| MarketingPsychology | Psychology applied to conversions |
| AISEO | Gets cited in ChatGPT/AI answers |
| PricingStrategy | Optimizes paywalls and upgrade flows |
| ProgrammaticSEO | Builds hundreds of SEO pages at scale |
| A/BTesting | Plans conversion experiments |

### Video Editing

| Skill | Advertised function |
| :--- | :--- |
| Remotion | Creates videos with React code |
| FFmpeg | Trims, cuts and exports for Reels/Shorts |
| RemotionCaptions | Animated captions for videos |
| SlackGIFCreator | Small, optimized animated GIFs |
| HyperFrames | Motion graphics for videos |
| RemotionMaps | Animated routes and map explainers |
| video-use | Edits video by editing the transcript |
| VideoEdit | Trims, resizes, overlays and compresses |

## Next candidates to evaluate for adoption

1. **Playwright / WebappTesting** — real-browser evidence for the QA gate.
2. **StaticAnalysis + DifferentialReview** — security pass inside the
   verification gate, alongside the Anti-AI-Slop Audit.
3. **SkillCreator** — authoring discipline for growing `skills/` lean.
4. **FrontendDesign** — anti-generic-UI patterns for front-end phases.
