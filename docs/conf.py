# Configurazione Sphinx della documentazione di ePAS - UGov PJ UWeb Timesheet.
#
# Build locale (dalla root del repository):
#   ./mvnw test -Dtest=OpenApiSpecTest
#   pip install -r docs/requirements.txt
#   sphinx-build -W -b html docs _build/html
#
# Il primo comando genera target/openapi/openapi.json, la specifica OpenAPI del servizio da cui
# è costruita la pagina di riferimento delle API REST (api/index.html).

import os
import shutil

from sphinx.util import logging

import docs_cnr_theme

# La versione è quella del servizio, letta dal file VERSION nella root del repository.
with open(os.path.join(os.path.dirname(__file__), '..', 'VERSION')) as version_file:
    release = version_file.read().strip()
version = release

project = 'ePAS - UGov PJ UWeb Timesheet'
author = 'IIT - Consiglio Nazionale delle Ricerche'
copyright = '2024-2026 Consiglio Nazionale delle Ricerche'

language = 'it'
master_doc = 'index'
source_suffix = '.rst'
smartquotes = False
exclude_patterns = ['requirements.txt']

extensions = ['docs_cnr_theme']

html_theme = 'docs_cnr_theme'
html_theme_path = [docs_cnr_theme.get_html_theme_path()]
html_title = project
html_logo = 'logo.png'
html_favicon = '_static/favicon.ico'
html_static_path = ['_static']
html_show_sourcelink = False
html_copy_source = False
# Template che sovrascrivono quelli di docs_cnr_theme (link nell'intestazione, niente analytics,
# banner dei cookie e menu "Scarica").
templates_path = ['_templates']
# File copiati così come sono nel sito: api/index.html con Redoc.
html_extra_path = ['_extra']

OPENAPI_SPEC = os.path.join(os.path.dirname(__file__), '..', 'target', 'openapi', 'openapi.json')


def copy_openapi_spec(app, exception):
    """Copia nel sito la specifica OpenAPI letta da Redoc in api/index.html."""
    if exception is not None or app.builder.format != 'html':
        return
    if not os.path.exists(OPENAPI_SPEC):
        # Con sphinx-build -W l'avviso fa fallire la build: il riferimento delle API non può
        # essere pubblicato senza la specifica.
        logging.getLogger(__name__).warning(
            'Specifica OpenAPI non trovata in %s: eseguire prima '
            '"./mvnw test -Dtest=OpenApiSpecTest"', os.path.normpath(OPENAPI_SPEC))
        return
    shutil.copyfile(OPENAPI_SPEC, os.path.join(app.outdir, 'api', 'openapi.json'))


def setup(app):
    # I link del footer del tema (privacy, cookie, note legali) puntano a pagine relative alla
    # radice del sito, che su github.io non esistono.
    app.site_data['data']['footer_links'] = []
    app.connect('build-finished', copy_openapi_spec)
