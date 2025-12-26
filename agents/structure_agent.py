def extract_sections(pages):
    sections = []

    for page in pages:
        content = page.get("content", "")
        url = page.get("url", "")

        sentences = content.split(". ")

        for sentence in sentences:
            if len(sentence.split()) > 6:
                sections.append({
                    "source": url,
                    "text": sentence.strip()
                })

    return sections
