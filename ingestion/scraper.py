"""
ingestion/scraper.py

fetches stripe documentation pages and saves them to disk

OutPut: data/raw/*.json (one file per page)

Each saved file contains:

{
    url
    pages title
    section
    content
    scraped date
}

"""

import os      # creating files and directoy
import json    # save files in json formart
import time    # time
import requests # using for api
from bs4 import BeautifulSoup   # used for parsing html 
from datetime import datetime   # for date
from tqdm import tqdm  # its use for progress bar
import re


#-------------Output directory -------------------
output_dir = "data/raw"
os.makedirs(output_dir,exist_ok=True)


#-------------------stripe doc pages to scrape---------------
#these are stable, content-rich pages that dont require JavaScript.
#Covers: auth, payments, webhooks , API keys , errors, rate limits

STRIPE_URLS = [
    # Core API concepts
    ("authentication",   "https://docs.stripe.com/keys"),
    ("authentication",   "https://docs.stripe.com/authentication"),
    ("api_basics",       "https://docs.stripe.com/api"),
    ("api_basics",       "https://docs.stripe.com/api/errors"),
    ("api_basics",       "https://docs.stripe.com/api/pagination"),
    ("api_basics",       "https://docs.stripe.com/api/expanding_objects"),
    ("api_basics",       "https://docs.stripe.com/api/metadata"),
    ("api_basics",       "https://docs.stripe.com/api/idempotent_requests"),
    ("api_basics",       "https://docs.stripe.com/api/versioning"),
 
    # Payments
    ("payments",         "https://docs.stripe.com/payments"),
    ("payments",         "https://docs.stripe.com/payments/accept-a-payment"),
    ("payments",         "https://docs.stripe.com/payments/paymentintents"),
    ("payments",         "https://docs.stripe.com/payments/payment-methods"),
    ("payments",         "https://docs.stripe.com/payments/3d-secure"),
    ("payments",         "https://docs.stripe.com/payments/refunds"),
 
    # Customers
    ("customers",        "https://docs.stripe.com/api/customers"),
    ("customers",        "https://docs.stripe.com/invoicing/customer"),
 
    # Webhooks
    ("webhooks",         "https://docs.stripe.com/webhooks"),
    ("webhooks",         "https://docs.stripe.com/webhooks/quickstart"),
    ("webhooks",         "https://docs.stripe.com/webhooks/signatures"),
 
    # Subscriptions
    ("subscriptions",    "https://docs.stripe.com/billing/subscriptions/overview"),
    ("subscriptions",    "https://docs.stripe.com/billing/subscriptions/build-subscriptions"),
    ("subscriptions",    "https://docs.stripe.com/api/subscriptions"),
 
    # Testing
    ("testing",          "https://docs.stripe.com/testing"),
    ("testing",          "https://docs.stripe.com/test-mode"),
 
    # Rate limits & errors
    ("errors",           "https://docs.stripe.com/error-codes"),
    ("errors",           "https://docs.stripe.com/error-handling"),
    ("errors",           "https://docs.stripe.com/rate-limits"),
]
 
# ── HTTP headers ─────────────────────────────────────────────────
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}


#-------------Text Extraction -----------

def extract_text(soup:BeautifulSoup)-> str:
    """
     Extract clean readable text from a stripe docs page

     strategy:
     1. remove nav,footer , scripts, styles we dont want menus
     2.find the main content container
     3.Extract text preserving paragraph structure
    """

    #remove the noise elements or tags
    for tag in soup.find_all(["nav","footer","script","style","aside"]):
        tag.decompose()


    # stripe docs main content is usually inside <main> or article-like divs

    main = (
        soup.find("main")
        or soup.find("article")
        or soup.find("div",{"class":lambda c: c and "content" in c})
        or soup.body
    )

    if not main:
        return ""
    
    # Extract text paragraph by paragraph preseves the structure

    paragraphs = []
    for element in main.find_all(["p","h1","h2","h3","h4","li","pre","code"]):
        text = element.get_text(separator=" ",strip=True)
        if text and len(text)>20 :  # only lengthy paragraph include
            paragraphs.append(text)

    return "\n\n".join(paragraphs)

def extract_title(soup: BeautifulSoup)->str:
    """ EXtract page title"""

    tag = soup.find("h1") or soup.find("title")
    return tag.get_text(strip=True) if tag else "untitled"

def fix_underscores(text: str) -> str:
    """
    Stripe docs render snake_case params with spaces around underscores.
    "starting _ after" → "starting_after"
    """
    while " _ " in text:
        text = re.sub(r'([\w]+)\s_\s([\w]+)', r'\1_\2', text)
    return text


def remove_duplicates(text: str) -> str:
    """
    Remove duplicate paragraphs caused by BeautifulSoup
    extracting the same content from multiple HTML elements.
    """
    paragraphs = text.split("\n\n")
    seen = set()
    unique = []

    for para in paragraphs:
        normalized = para.strip()
        if normalized and normalized not in seen:
            seen.add(normalized)
            unique.append(normalized)

    return "\n\n".join(unique)


def clean(text: str) -> str:
    """
    Run all cleaning steps in order.
    Call this on every doc before chunking.
    """
    text = fix_underscores(text)
    text = remove_duplicates(text)
    return text.strip()



def scrape_page(section:str,url:str)-> dict| None:
    """
    Fetch a single Stripe docs URL and return structured data
    Returns None if fetch fils
    """

    try:
        response = requests.get(url,headers=HEADERS,timeout=15)

        if response.status_code!=200:
            print(f" x{response.status_code} - {url}")
            return None
        
        soup = BeautifulSoup(response.text,"html.parser")
        content = extract_text(soup)
        content = clean(content)

        if len(content)<100:
            print(f" x Too litle content extracted - {url}")
            return None
        
        return{
            "url":url,
            "title":extract_title(soup),
            "section":section,
            "content":content,
            "char_count":len(content),
            "scraped_at":datetime.utcnow().isoformat()
        }
    
    except requests.exceptions.Timeout:
        print(f" x Timeout - {url}")
        return None
    
    except requests.exceptions.RequestException as e:
        print(f" x request error - {url} - {e}")
        return None
    
#-------Save to Disk ---------------

def save_page(data:dict)->str:

    """
    save page data as JSON to data/raw/
    filename derived from url slug

    """

    slug = data['url'].rstrip("/").split("/")[-1] or "index"
    filename = f"{data['section']}_{slug}.json"
    filepath = os.path.join(output_dir,filename)

    with open(filepath,"w",encoding="utf-8") as f:
        json.dump(data,f,indent=2,ensure_ascii=False)

    return filepath
    
    # ------------Main-------------

def run_scraper(delay: float = 1.5):
    """
    Scraper all Stripe doc URLs

    delay: seconds between requests be polite to stripe severs

    """

    print(f"Strating scrape of {len(STRIPE_URLS)} pages ....")
    print(f"output directory: {output_dir}\n")

    success = 0
    failed = 0
    failed_urls = []

    for section,url in tqdm(STRIPE_URLS,desc="Scraping"):
        data = scrape_page(section, url)

        if data:
            filepath = save_page(data)
            tqdm.write(f"  ✓ {data['title'][:50]:<50} {data['char_count']:>6} chars")
            success += 1
        else:
            failed += 1
            failed_urls.append(url)
 
        # Rate limiting — don't hammer Stripe's servers
        time.sleep(delay)
 
    # Summary
    print(f"\n{'─' * 60}")
    print(f"Done. Success: {success} | Failed: {failed}")
    print(f"Files saved to: {output_dir}/")
 
    if failed_urls:
        print(f"\nFailed URLs:")
        for url in failed_urls:
            print(f"  - {url}")

# ----------Loader (used by other modules)-----------
def load_scraped_docs(data_dir:str = output_dir )->list[dict]:
    """
    Load all saved json files form disk
    used by the Chunker in the pipeline step

    Returns List of dicts with keys: url , title ,section , content
    """

    docs = []
    json_files = [f for f in os.listdir(data_dir) if f.endswith(".json")]
    
    if not json_files:
        raise FileNotFoundError(
            f"No Scraped docs found in (data_dir) Run scraper first"
        )
    
    for filename in sorted(json_files):
        filepath = os.path.join(data_dir,filename)
        with open(filepath, "r" , encoding='utf-8') as f:
            docs.append(json.load(f))

    print(f"Loaded {len(docs)} documents from {data_dir}")

    return docs

#------------Entery point----------

if __name__ == "__main__":
    run_scraper(delay=1.5)