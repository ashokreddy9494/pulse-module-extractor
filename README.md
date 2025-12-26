# Pulse – Module Extraction AI Agent

## Overview
This project implements an **AI-powered agentic system** that extracts structured
**modules and submodules** from documentation-based help websites.

The system crawls documentation URLs, processes and normalizes content, infers
logical product modules and submodules, and outputs a clean, structured JSON
representation grounded entirely in the source content.

---

## Key Features
- Agent-based modular architecture
- Recursive documentation crawling
- Content cleaning and normalization
- Automatic module & submodule inference
- Deterministic, explainable synthesis logic
- Confidence scores for extracted modules
- JSON output suitable for downstream consumption

---

## Architecture (Agentic Design)

The system is implemented as a **multi-agent pipeline**:

1. **Crawler Agent**
   - Crawls documentation pages within the same domain
   - Filters out navigation, headers, footers, scripts
   - Collects raw textual content

2. **Structure Agent**
   - Normalizes crawled text into meaningful documentation sections
   - Filters noise and very short fragments
   - Preserves source references

3. **Synthesis Agent**
   - Groups semantically related sections into product modules
   - Infers submodules under each module
   - Generates grounded descriptions
   - Assigns confidence scores based on evidence volume

This agent-based separation ensures clarity, extensibility, and robustness.

---

## Installation

### Prerequisites
- Python 3.9+
- macOS / Linux / Windows

### Setup
```bash
python3 -m venv venv
source venv/bin/activate
python3 -m pip install requests beautifulsoup4 lxml tqdm
