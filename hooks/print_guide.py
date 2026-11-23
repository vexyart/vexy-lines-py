# this_file: hooks/print_guide.py
"""Use the parent theme's print styles and Fly's page context for print-site 2.9."""

from importlib.resources import files as resources
from pathlib import Path

from fly_january.plugin import alias_materialx_plugins
from mkdocs.plugins import event_priority
from mkdocs.structure.files import File

PRINT_STYLES = ("css/print-site.css", "css/print-site-materialx.css")


@event_priority(100)
def on_config(config):
    # Fly's lookup aliases belong before the configured plugins in print-site's order check.
    plugins = config.plugins
    configured = list(plugins)
    if alias_materialx_plugins(plugins):
        for name in configured:
            dict.__setitem__(plugins, name, plugins.pop(name))
    config.extra_css[:0] = PRINT_STYLES


def on_files(files, config):
    for path in PRINT_STYLES:
        css = resources("mkdocs_print_site_plugin").joinpath(path)
        files.append(File.generated(config, path, content=css.read_bytes()))


def on_template_context(context, template_name, config):
    # print-site reuses the 404 context in a new environment without Fly's globals.
    if template_name == "404.html":
        page = config.plugins["print-site"].print_page
        return config.plugins["fly"].on_page_context(context, page, config)


def on_page_context(context, page, **kwargs):
    # Use the expanded topic index. A newline separates headings from print-site's tag markup.
    page.html = "\n" + page.content


def on_post_build(config):
    # The synthetic page also bypasses the normal post-page event.
    page = config.plugins["print-site"].print_page
    path = Path(page.file.abs_dest_path)
    html = config.plugins["fly"].on_post_page(path.read_text("utf-8"), page, config)
    # print-site resolves the topic index's relative home link to "#.".
    html = html.replace('href="#."', 'href="#index"')
    path.write_text(html, encoding="utf-8")
