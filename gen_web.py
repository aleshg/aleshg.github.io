from pathlib import Path

blog_index_template_path = Path('gen/templates/blog_index.html')
blog_index_output_path = Path('blog/index.html')
game_index = Path('gen/templates/game_index.html').read_text()
game_index_output_path = Path("index.html")
articles_dir_path = Path('gen/articles')

article_header_template = Path('gen/templates/article_header.html').read_text()
article_template = Path('gen/templates/article_template.html').read_text()

header_template = Path('gen/templates/header.html').read_text()
footer_template = Path('gen/templates/footer.html').read_text()


blog_index = blog_index_template_path.read_text()

articles_txt = ''

for article in articles_dir_path.iterdir():
    article_header= article_header_template
    article_header = article_header.replace('%title%', 'test title')
    article_header = article_header.replace('%subtitle%', 'test subtitle')
    
    articles_txt += article_header
    
blog_index = blog_index.replace('%articles%', articles_txt)


game_index = game_index.replace("%header%", header_template)
blog_index = blog_index.replace("%header%", header_template)
game_index = game_index.replace("%footer%", footer_template)
blog_index = blog_index.replace("%footer%", footer_template)


game_index_output_path.write_text(game_index)
blog_index_output_path.write_text(blog_index)

