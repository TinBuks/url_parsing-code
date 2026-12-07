from bs4 import BeautifulSoup
import urllib.request


def parse_google_doc(url):
    html = urllib.request.urlopen(url).read().decode("utf-8")
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table")
    for row in table.find_all("tr")[1:]:
        cols = [col.text.strip() for col in row.find_all("td")]
        if len(cols) >= 3:
            x, char, y = cols[0], cols[1], cols[2]
            print(f"x: {x}, char: {char}, y: {y}")

url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"

parse_google_doc(url)
