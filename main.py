import asyncio
import json
from typing import List
from crawl4ai import *

async def demo_basic_crawl():
    """Basic web crawling with markdown generation"""
    print("\n===1. Basic Web Crawling ===")

    async with AsyncWebCrawler() as crawler:
        results: List[CrawlResult] = await crawler.arun(
            url="https://news.ycombinator.com/",
        )

        for i, result in enumerate(results):
            print(f"Result {i + 1}: ")
            print(f"Success: {result.success}")
            if result.success:
                print(f"Markdown length: {len(result.markdown.raw_markdown)} chars")
                print(f"First 100 chars: {result.markdown.raw_markdown[:100]}...")
            else:
                print("Failed to crawl the URL")

async def demo_parallel_crawl():
    """Crawl multiple URLs in parallel"""
    print("\n===2. Parellel Crawling ===")

    urls = [
        "https://news.ycombinator.com",
        "https://example.com",
        "https://httpbin.org/html"
    ]

    async with AsyncWebCrawler() as crawler:
        results: List[CrawlResult] = await crawler.arun_many(
            urls=urls
        )

        print(f"Crawled {len(results)} URLs in parallel")
        for i, result in enumerate(results):
            print(
                f" {i + 1}. {result.url} - {'Success' if result.success else 'Failed'}"
            )

async def demo_fit_markdown():
    """
    Generate focused markdown with LLM content filter
    """
    async with AsyncWebCrawler() as crawler:
        result: CrawlResult = await crawler.arun(
            url="https://www.ggc.go.kr/site/main/home",
            # url="https://en.wikipedia.org/wiki/Python_(programming_language)",
            config=CrawlerRunConfig(
                markdown_generator=DefaultMarkdownGenerator(
                    content_filter=PruningContentFilter()
                )
            )
        )

        # print(f"Raw: {len(result.markdown.raw_markdown)} chars")
        # print(f"Fit: {len(result.markdown.fit_markdown)} chars")
        print(result.markdown.fit_markdown)

async def demo_media_and_links():
    """Extract media and links from a page"""
    async with AsyncWebCrawler() as crawler:
        result: CrawlResult = await crawler.arun("https://www.ggc.go.kr/site/main/home")

        for i, result in enumerate(result):
            images = result.media.get("images", [])
            print(f"Found {len(images)} images")

            internal_links = result.links.get("internal", [])
            external_links = result.links.get("external", [])
            print(f"Found {len(internal_links)} internal links")
            print(f"Found {len(external_links)} external links")

            with open("images.json", "w") as f:
                json.dump(images, f, indent=2)

            with open("links.json", "w") as f:
                json.dump(
                    {"internal": internal_links, "external": external_links},
                    f,
                    indent=2,
                )
    

async def main():
    # await demo_basic_crawl()
    # await demo_parallel_crawl()
    # await demo_fit_markdown()
    await demo_media_and_links()

if __name__ == "__main__":
    asyncio.run(main())