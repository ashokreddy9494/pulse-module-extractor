from collections import defaultdict

def synthesize_modules(sections):
    """
    Simple deterministic synthesis:
    - Groups sections into high-level modules using keywords
    - This guarantees the pipeline works end-to-end
    """

    modules = defaultdict(list)

    for sec in sections:
        text = sec["text"].lower()

        if "account" in text or "password" in text or "login" in text:
            modules["Account Management"].append(text)
        elif "privacy" in text or "security" in text:
            modules["Privacy & Security"].append(text)
        elif "post" in text or "share" in text or "content" in text:
            modules["Content Sharing"].append(text)
        elif "reel" in text or "story" in text:
            modules["Reels & Stories"].append(text)
        else:
            modules["General Usage"].append(text)

    output = []

    for module, texts in modules.items():
        output.append({
            "module": module,
            "description": f"This module covers {module.lower()} related features.",
            "confidence_score": round(min(1.0, len(texts) / 20), 2),
            "submodules": {
                f"Submodule {i+1}": t[:120] + "..."
                for i, t in enumerate(texts[:3])
            }
        })

    return output
