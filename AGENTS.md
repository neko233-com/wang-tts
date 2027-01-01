# Agent guidance
- Read .agents/skills/wang-tts/SKILL.md and PLAN.md. Keep Wang core pure: TTS, ADK and ML are optional separate libraries, not compiler features.
- Use canonical PascalCase, `const` / `var`, `@Test`, no nested classes, explicit version declarations and `CWANG=0`.
- Only focused, tiny, synthetic fixtures. Never download model weights, reference voices or call providers as part of the test suite. Preserve third-party code and model notices independently; no automatic redistribution. Never represent metadata or a declared provenance as actual consent, trust or fidelity.
- Do not use Python, shell, a remote API or FFmpeg as the production inference engine. Developer-only independent oracles must be explicit. Provider adapters are optional, caller-owned and fail closed; no automatic provider call or tool execution.
- Keep private creator data and output out of logs and commits. Treat identifiers as data, never filesystem paths. Avoid unnecessary full runs, clean only owned scratch/processes. Cross-platform claims demand actual scoped evidence.
