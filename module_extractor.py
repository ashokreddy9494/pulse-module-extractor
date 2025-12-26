import argparse
import json

from agents.crawler_agent import crawl_urls
from agents.structure_agent import extract_sections
from agents.synthesis_agent import synthesize_modules


def main(urls):
    # Step 1: Crawl documentation pages
    pages = crawl_urls(urls)

    # Step 2: Extract meaningful sections
    sections = extract_sections(pages)

    # Step 3: Synthesize modules & submodules
    modules = synthesize_modules(sections)

    # Step 4: Save output to JSON
    output_path = "output/result.json"
    with open(output_path, "w") as f:
        json.dump(modules, f, indent=2)

    print(f"✅ Saved output to {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Pulse Module Extraction AI Agent")
    parser.add_argument(
        "--urls",
        nargs="+",
        required=True,
        help="One or more documentation URLs"
    )

    args = parser.parse_args()
    main(args.urls)
