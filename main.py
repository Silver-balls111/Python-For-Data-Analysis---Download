import os
import time
from pathlib import Path

import bs4
import pypdf
import requests
from weasyprint import HTML


def remove_elements_by_attribute(
    soup: bs4.BeautifulSoup,
    tag: str,
    attribute: str,
    values: list,
) -> None:
    for value in values:
        elements = soup.find_all(tag, {attribute: value})
        for element in elements:
            element.decompose()


directory = os.getcwd() + "/pythonForDataAnalysis/chapters"
os.makedirs(directory, exist_ok=True)
os.chdir(directory)

url = "https://wesmckinney.com/book/"
while True:
    res = requests.get(url)
    res.raise_for_status()

    soup = bs4.BeautifulSoup(res.text, "html.parser")

    div_ids_to_remove = [
        "quarto-sidebar-glass",
        "quarto-margin-sidebar",
        "quarto-search-results",
    ]
    header_to_remove = ["quarto-header"]
    nav_to_remove = ["quarto-sidebar"]

    remove_elements_by_attribute(
        soup,
        "div",
        "id",
        div_ids_to_remove,
    )

    remove_elements_by_attribute(
        soup,
        "header",
        "id",
        header_to_remove,
    )

    remove_elements_by_attribute(
        soup,
        "nav",
        "id",
        nav_to_remove,
    )
    remove_elements_by_attribute(
        soup,
        "footer",
        "class",
        ["footer"],
    )

    # You may use any of the following method to remove the extra whitespace that remains in pdf
    # because of removing the header. body and class method leave some what noticeable amount of
    # whitespace even after trying to removing it, so i prefer creating a new head tag.

    # body = soup.find("body")
    # if body:
    #     body["style"] = "padding-top: 0 !important; margin-top: 0 !important;"

    # body = soup.body
    # if body:
    #     classes = body.get("class", [])
    #     # Remove nav-fixed and any other nav-related that trigger padding
    #     new_classes = [
    #         c for c in classes if c not in ["nav-fixed", "nav-sidebar", "floating"]
    #     ]
    #     body["class"] = new_classes

    head = soup.find("head")
    style_tag = soup.new_tag("style")
    style_tag.string = """
        body.nav-fixed {
            padding-top: 0 !important;
        }
        #quarto-content, .content {
            margin-top: 0 !important;
            padding-top: 0 !important;
        }
    """
    head.append(style_tag)

    title = soup.select("h1")[0].get_text()
    print(f'HTML Parsed for "{title}" - {time.ctime()}')
    log = open("../logFile.txt", "a", encoding="utf-8")
    log.write(f'HTML Parsed for "{title}" - {time.ctime()}\n')

    modified_html = str(soup)
    HTML(string=modified_html, base_url=url).write_pdf(f"{title}.pdf")
    print(f"{title}.pdf created successfully - {time.ctime()}\n\n")
    log.write(f"{title}.pdf created successfully - {time.ctime()}\n\n")

    try:
        next_page_elem = soup.select("div.nav-page:nth-child(2) > a:nth-child(1)")[0]
        url = "https://wesmckinney.com/book" + str(next_page_elem.get("href"))[1:]
    except IndexError:
        message = "-" * 100 + "\nNo next page found. Exiting...\n" + "-" * 100
        print(message)
        log.write(message)
        break

chapters = {}
for filename in os.listdir("."):
    if filename.endswith(".pdf"):
        selectedPdf = Path(directory) / filename
        chapters[filename] = selectedPdf.stat().st_ctime

chapters = dict(sorted(chapters.items(), key=lambda item: item[1]))

writer = pypdf.PdfWriter()
message = "\n" + "-" * 100 + "\n Started Merging of PDF's... \n" + "-" * 100
print(message)
log.write(message)

for pdfFilename in chapters.keys():
    writer.append(pdfFilename)
    print(f"\n Merged {pdfFilename} - {time.ctime()}")
    log.write(f"\n Merged {pdfFilename} - {time.ctime()}")

with open("../pythonForDataAnalysis.pdf", "wb") as file:
    writer.write(file)
    message = (
        "\n"
        + "-" * 100
        + "\n Successfully Created pythonForDataAnalysis.pdf \n"
        + "-" * 100
    )
    print(message)
    log.write(message)
    log.close()
