---
title: "Web Scraping with Python and BeautifulSoup: Convert HTML to Markdown"
description: "Basic Python web scraping tutorial using requests and BeautifulSoup, plus conversion of extracted HTML content into Markdown."
date: 2024-06-07
lastmod: 2026-12-25
topics: [python]
tags: ["linux", "python", "webscraping", "beautifulsoup4", "markdown"]
aliases:
  - "/blog/2024/06/07/basics-web-scraping-python3-beautifulsoup4-and-convert-to-markdown/"
  - "/linux/python/webscraping/basics-web-scraping-using-python3-with-beautifulsoup4-and-then-convert-to-markdown/"
---

Basic web scraping using Python3 with BeautifulSoup4 and then converting to Markdown
<!--more-->
## Basic Python BeautifulSoup4 web scraping and then Markdown

Install the packages, ideally in a virtual environment:

```bash
pip install requests
pip install beautifulsoup4
pip install markdownify
```

Then run the Python code. Only scrape sites that allow it: check their terms and `robots.txt` first.

```python
import markdownify

import requests
from bs4 import BeautifulSoup

def beautifulsoup_web_scrape_url(url):
  response = requests.get(url, timeout=10)
  response.raise_for_status()
  soup = BeautifulSoup(response.content, 'html.parser')
  return str(soup)

url = "https://www.antoniofeijao.com/"

data = beautifulsoup_web_scrape_url(url)

print(data)



# convert HTML to Markdown
h = markdownify.markdownify(data, heading_style="ATX") 
  
print(h)


f = open("result.txt", "w", encoding="utf-8")
f.write("##result file done. Woops! I have deleted the content!##\n\n")
f.write(h)
f.close()

# open and read the file after overwriting it:
f = open("result.txt", "r", encoding="utf-8")
print(f.read())
f.close()


```

## Inspiration from

* <https://youtu.be/od6AaKhKYmg> - `How to do Web Scraping in 2024 with LLM Agents` from `Prompt Engineering`
* <https://www.w3schools.com/python/python_file_write.asp>
* <https://www.geeksforgeeks.org/how-to-convert-html-to-markdown-in-python/>

* <https://en.wikipedia.org/wiki/Web_scraping>
* <https://pypi.org/project/beautifulsoup4/>

---

## Happy learning

by [Antonio Feijao UK](https://www.antoniofeijao.com/)
