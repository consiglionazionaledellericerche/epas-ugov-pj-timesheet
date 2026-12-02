Come contribuire
================

È possibile contribuire al progetto con le modalità standard della comunità open source:
apri una `issue <https://github.com/consiglionazionaledellericerche/epas-ugov-pj-timesheet/issues>`_
e proponi le modifiche con una pull request. Ogni contributo per correggere bug o migliorare il
servizio è benvenuto.

Build del servizio
------------------

Il servizio è un'applicazione Spring Boot che richiede Java 25. Per compilarlo ed eseguire i
test:

.. code-block:: bash

   ./mvnw test

Documentazione
--------------

Questa documentazione è scritta in reStructuredText nella cartella ``docs/`` e generata con
`Sphinx <https://www.sphinx-doc.org>`_. Il riferimento delle API REST è invece generato dalla
specifica OpenAPI del servizio, che il test ``OpenApiSpecTest`` salva in
``target/openapi/openapi.json``. Per generare la documentazione in locale:

.. code-block:: bash

   ./mvnw test -Dtest=OpenApiSpecTest
   python3 -m venv .venv
   .venv/bin/pip install -r docs/requirements.txt
   .venv/bin/sphinx-build -W -b html docs _build/html

La documentazione viene verificata su ogni pull request che modifica ``docs/``, il codice o la
versione e, dopo il merge su ``main``, pubblicata automaticamente su GitHub Pages.

Le pagine descrittive sono scritte a mano: se una modifica al codice cambia parametri di
configurazione, task schedulati o comportamento del servizio, aggiorna anche ``docs/`` nella
stessa pull request.
