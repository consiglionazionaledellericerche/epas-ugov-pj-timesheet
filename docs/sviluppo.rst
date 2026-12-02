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
`Sphinx <https://www.sphinx-doc.org>`_. Per generarla in locale:

.. code-block:: bash

   python3 -m venv .venv
   .venv/bin/pip install -r docs/requirements.txt
   .venv/bin/sphinx-build -W -b html docs _build/html

Le modifiche alla cartella ``docs/`` vengono verificate su ogni pull request e, dopo il merge
su ``main``, pubblicate automaticamente su GitHub Pages.
