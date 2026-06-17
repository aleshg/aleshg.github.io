from pathlib import Path

blog_index_template_path = Path('gen/templates/blog_index.html')
blog_index_output_path = Path('blog/index.html')
game_index = Path('gen/templates/game_index.html').read_text()
game_index_output_path = Path("index.html")
roadmap_index = Path('gen/templates/roadmap_index.html').read_text()
roadmap_index_output_path = Path("roadmap/index.html")
articles_dir_path = Path('gen/articles')

article_header_template = Path('gen/templates/article_header.html').read_text()
article_template = Path('gen/templates/article_template.html').read_text()

header_template = Path('gen/templates/header.html').read_text()
footer_template = Path('gen/templates/footer.html').read_text()

category_template = """
<div class="roadmap-category">
    <div class="roadmap-category-title">%category%</div>
    %items%
</div>
"""

item_template = """
<div class="roadmap-item">
    <span class="roadmap-feature">%feature%</span>
    <span class="roadmap-status roadmap-status-%status-class%">
        %status%
    </span>
</div>
"""

blog_index = blog_index_template_path.read_text()

articles_txt = ''

for article_path in articles_dir_path.iterdir():
    
    article_txt = Path(article_path).read_text()
    article_lines = article_txt.splitlines()
    
    article_filename = str(article_path).split('/')[-1].split('.')[0]
    
    title = article_lines[0]
    subtitle = article_lines[1]
    content = '\n'.join(article_lines[2:])
    
    
    article_header= article_header_template
    article_header = article_header.replace('%title%', title)
    article_header = article_header.replace('%subtitle%', subtitle)
    article_header = article_header.replace('%blog-file%', article_filename)
    
    articles_txt += article_header
    
    article_page = article_template
    article_page = article_page.replace('%title%', title)
    article_page = article_page.replace('%content%', content)
    article_page = article_page.replace('%header%', header_template)
    
    Path("blog/" + article_filename + ".html").write_text(article_page)
    
    
blog_index = blog_index.replace('%articles%', articles_txt)


game_index = game_index.replace("%header%", header_template)
blog_index = blog_index.replace("%header%", header_template)
game_index = game_index.replace("%footer%", footer_template)
blog_index = blog_index.replace("%footer%", footer_template)


game_index_output_path.write_text(game_index)
blog_index_output_path.write_text(blog_index)


import csv
from collections import defaultdict

roadmap_csv_path = Path("gen/roadmap.csv")

categories = defaultdict(list)

with open(roadmap_csv_path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        categories[row["Category"]].append(row)

roadmap_html = ""

for category, items in categories.items():

    items_html = ""

    for item in items:

        status_class = (
            item["Status"]
            .lower()
            .replace(" ", "-")
        )

        entry = item_template
        entry = entry.replace("%feature%", item["Feature"])
        entry = entry.replace("%status%", item["Status"])
        entry = entry.replace("%status-class%", status_class)

        items_html += entry

    category_html = category_template
    category_html = category_html.replace(
        "%category%",
        category
    )
    category_html = category_html.replace(
        "%items%",
        items_html
    )

    roadmap_html += category_html

roadmap_index = roadmap_index.replace(
    "%roadmap-categories%",
    roadmap_html
)

roadmap_index_output_path.write_text(roadmap_index)

