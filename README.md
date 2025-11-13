# Dynamic Knowledge Base Updater + Multimodal Extension


This repository contains two related packages:

- `kb_updater/` - the dynamic knowledge base updater (ingest -> embed -> vector store).
- `multimodal_kb/` - scaffolding to extend the chatbot with multimodal capabilities (image input understanding and image generation) using Google PaLM / Gemini (placeholder code).

This multimodal extension provides:
- helper functions to convert images to/from base64
- placeholder client wrappers to call Google generative APIs (text + images + multimodal interpret)
- a multimodal handler that orchestrates interpretation and generation

**Important**: The Google API code is intentionally left as placeholders to avoid shipping secrets or depending on a specific client version. Follow Google's Generative AI official docs and swap in real API calls in `multimodal_kb/gcloud_client.py`.

See `multimodal_kb/README.md` for more details.
