
from ddgs import DDGS
from bs4 import BeautifulSoup
import requests
import concurrent.futures
from fake_useragent import UserAgent

def perform_search(query):
    """
    Searches DuckDuckGo for the given query.
    Returns a list of search result dictionaries (title, href, body).
    """
    print(f"Searching for: {query}")
    try:
        # Using ddgs (duckduckgo-search) to get text results
        # max_results limits the number of results to fetch
        results = list(DDGS().text(query, max_results=5))
        return results
    except Exception as e:
        print(f"Error performing search: {e}")
        return []

def extract_content(url):
    """
    Fetches the URL and extracts the main text content.
    Returns the text content or an error message.
    """
    try:
        ua = UserAgent()
        headers = {'User-Agent': ua.random}
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')

            # Remove unwanted elements
            for script in soup(["script", "style", "nav", "footer", "header", "aside"]):
                script.extract()

            # Get text and clean it
            text = soup.get_text()
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)

            return text[:5000] # Limit to 5000 characters
        else:
            return f"Failed to retrieve content. Status code: {response.status_code}"
    except Exception as e:
        return f"Error extracting content: {e}"

def deep_research(query):
    """
    Orchestrates the search and scraping process.
    Returns a list of dictionaries containing search result info and scraped content.
    """
    search_results = perform_search(query)
    research_data = []

    # Use ThreadPoolExecutor to scrape pages concurrently
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        future_to_result = {executor.submit(extract_content, res['href']): res for res in search_results}

        for future in concurrent.futures.as_completed(future_to_result):
            res = future_to_result[future]
            try:
                content = future.result()
                research_data.append({
                    "title": res['title'],
                    "url": res['href'],
                    "snippet": res['body'],
                    "content": content
                })
            except Exception as e:
                print(f"Error processing {res['href']}: {e}")
                research_data.append({
                    "title": res['title'],
                    "url": res['href'],
                    "snippet": res['body'],
                    "content": f"Error processing content: {e}"
                })

    return research_data
