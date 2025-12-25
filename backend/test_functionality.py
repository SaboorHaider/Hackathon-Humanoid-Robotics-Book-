import os
from dotenv import load_dotenv
from main import (
    setup_logging,
    load_config,
    get_all_urls,
    extract_text_from_url,
    chunk_text,
    crawl_urls
)
import logging

def test_functionality():
    """Test the core functionality without external services."""
    setup_logging()
    logging.info("Testing core functionality...")

    # Test URL extraction from a sample URL
    target_url = "https://hackathon-humanoid-robotics-book-one.vercel.app/"
    logging.info(f"Testing URL extraction from: {target_url}")

    try:
        urls = get_all_urls(target_url)
        logging.info(f"Found {len(urls)} URLs")

        if urls:
            # Test text extraction from the first URL
            first_url = urls[0]
            logging.info(f"Testing text extraction from: {first_url}")

            title, content = extract_text_from_url(first_url)
            logging.info(f"Extracted title: {title[:50]}..." if title else "No title extracted")
            logging.info(f"Content length: {len(content)} characters")

            # Test chunking functionality
            if content:
                logging.info("Testing chunking functionality...")
                chunks = chunk_text(content, chunk_size=500, overlap=100)
                logging.info(f"Text chunked into {len(chunks)} pieces")

                # Show first chunk as sample
                if chunks:
                    first_chunk = chunks[0]
                    logging.info(f"First chunk ID: {first_chunk['id']}")
                    logging.info(f"First chunk length: {len(first_chunk['content'])} characters")
                    logging.info(f"First chunk preview: {first_chunk['content'][:100]}...")

    except Exception as e:
        logging.error(f"Error during testing: {e}")
        # Fallback to crawling if sitemap doesn't work
        logging.info(f"Attempting to crawl URLs from: {target_url}")
        crawled_urls = crawl_urls(target_url, max_pages=5)
        logging.info(f"Crawled {len(crawled_urls)} URLs")

        if crawled_urls:
            first_crawled_url = crawled_urls[0]
            logging.info(f"Testing text extraction from crawled URL: {first_crawled_url}")
            title, content = extract_text_from_url(first_crawled_url)
            logging.info(f"Extracted title: {title[:50]}..." if title else "No title extracted")
            logging.info(f"Content length: {len(content)} characters")

            if content:
                chunks = chunk_text(content, chunk_size=500, overlap=100)
                logging.info(f"Text chunked into {len(chunks)} pieces")


if __name__ == "__main__":
    test_functionality()
    print("Functionality test completed! Check pipeline.log for details.")