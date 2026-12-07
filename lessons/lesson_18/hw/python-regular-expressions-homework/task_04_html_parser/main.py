
import re
from collections import Counter

html = """
<html>
    <body>
        <h1>Python Development</h1>
        <p>Learn Python programming.</p>
        <h2>Regular Expressions</h2>
        <p>Find and replace text.</p>
        <a href="https://python.org">Python</a>
        <a href="https://docs.python.org">Documentation</a>
    </body>
</html>
"""


def find_tags(html: str) -> dict:
    """Analyzes HTML tags, headers and links."""

    tag_pattern = re.compile(r"</?(\w+)[^>]*>")
    tags = tag_pattern.findall(html)

    paragraph_count = len(re.findall(r"<p(?:\s[^>]*)?>", html))

    header_pattern = re.compile(r"<h[12]>(.*?)</h[12]>")
    header_text = header_pattern.findall(html)

    link_pattern = re.compile(r'<a.*?href="([^"]+)".*?>.*?</a>')
    link_urls = link_pattern.findall(html)

    formatted_html = re.sub(
        r'(<a\b[^>]*>).*?(</a>)',
        r'\1LINK\2',
        html
    )

    tag_statistics = dict(Counter(tags))

    print("All tags:", tags)
    print("Paragraph count:", paragraph_count)
    print("Headers:", header_text)
    print("URLs:", link_urls)
    print("\nUpdated HTML:")
    print(formatted_html)
    print("\nTag statistics:", tag_statistics)

    return {
        "tags": tags,
        "paragraph_count": paragraph_count,
        "headers": header_text,
        "urls": link_urls,
        "updated_html": formatted_html,
        "tag_statistics": tag_statistics
    }


find_tags(html)
