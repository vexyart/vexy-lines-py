# this_file: hooks/print_guide.py
"""Adapt print-site 2.9's standalone render to the site's normal MkDocs lifecycle."""

from importlib.resources import files as resources
from pathlib import Path

from mkdocs.plugins import event_priority
from mkdocs.structure.files import File

PRINT_STYLES = ("css/print-site.css", "css/print-site-materialx.css")
template_globals = {}


def on_config(config):
    config.extra_css.extend(PRINT_STYLES)


def on_files(files, config):
    for path in PRINT_STYLES:
        css = resources("mkdocs_print_site_plugin").joinpath(path)
        files.append(File.generated(config, path, content=css.read_bytes()))


@event_priority(-100)
def on_env(env, config, files):
    template_globals.clear()
    template_globals.update(env.globals)
    # Capture the expanded topic listings and separate leading headings from tag markup.
    printer = config.plugins["print-site"]
    for file in files.documentation_pages():
        page = file.page
        if page is not None and page.content is not None:  # Dirty builds skip untouched pages.
            printer.on_page_content("\n" + page.content, page=page, config=config, files=files)


def on_template_context(context, template_name, **kwargs):
    # print-site renders with a fresh Jinja environment and the 404 template's context.
    if template_name == "404.html":
        for name, value in template_globals.items():
            context.setdefault(name, value)


def on_post_build(config):
    # The print plugin writes its standalone guide after normal template processing.
    basename = config.plugins["print-site"].config["print_page_basename"]
    guide = File(f"{basename}.md", config.docs_dir, config.site_dir, config.use_directory_urls)
    path = Path(guide.abs_dest_path)
    html = path.read_text(encoding="utf-8").replace('href="#."', 'href="#index"')
    html = config.plugins.on_post_template(html, template_name=guide.dest_uri, config=config)
    path.write_text(html, encoding="utf-8")
