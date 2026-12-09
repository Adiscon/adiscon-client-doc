# Website look for the HTML manuals

The HTML manuals (Furo theme) are wrapped in the header and footer of the
website they are published on, so that they look like part of the product
site. `conf_common.configure_site_theme()` turns this on for every product
`conf.py`.

- `sites.json`: per manual the product name, mark, accent colour, header
  menu, call-to-action and footer columns, plus the Adiscon product bar.
  The menus mirror `content/sites/<site>.yaml` in
  `Adiscon/adiscon-web-platform`; update this file when those menus change.
  `winsyslog-j` uses the `winsyslog` entry.
- `templates/page.html`: header and footer around Furo's page.
- `static/site-theme/`: CSS, a small menu script (no inline code), the
  Geist fonts (SIL Open Font License, `fonts/OFL.txt`) and the product marks.

Only Furo HTML builds (`html`, `dirhtml`, `singlehtml`) change. CHM
(Alabaster), PDF, linkcheck and spelling builds are untouched. Page titles,
canonical URLs, JSON-LD and the sitemap are unchanged. To build the plain Furo
look, set `DISABLE_SITE_THEME=1`.

Labels are passed through a macro that writes "MonitorWare&#32;Agent", because
the WinSyslog builds rewrite the plain text "MonitorWare Agent" in all HTML
output.
