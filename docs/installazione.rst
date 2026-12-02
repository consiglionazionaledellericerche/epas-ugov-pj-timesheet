Installazione e configurazione
==============================

Il servizio si installa con Docker Compose su un server Linux, usando il file
``docker-compose.yml`` e il file ``.env`` presenti nel repository.

Prerequisiti
------------

- Docker con il plugin Docker Compose.
- Le informazioni di accesso al database Oracle, da richiedere a Cineca: **TNS Oracle**, nome
  dello schema SQL, username e password.
- Normalmente Cineca permette l'accesso al database Oracle solo tramite VPN, da richiedere
  eventualmente a Cineca (vedi :ref:`vpn`).
- Un utente ePAS con il ruolo *Consultatore riepiloghi orari e assenze* (vedi
  :doc:`configurazione-epas`).

Download dei file di configurazione
-----------------------------------

Nella cartella in cui installare il servizio scarica ``docker-compose.yml`` e il ``.env`` di
esempio:

.. code-block:: bash

   curl --remote-name-all https://raw.githubusercontent.com/consiglionazionaledellericerche/epas-ugov-pj-timesheet/main/{docker-compose.yml,.env}

Normalmente non è necessario modificare ``docker-compose.yml``, mentre è obbligatorio
impostare nel ``.env`` i parametri per la connessione al database Oracle e per l'accesso alle
API REST di ePAS.

.. _parametri-env:

Parametri del file ``.env``
---------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 55 20

   * - Parametro
     - Descrizione
     - Default
   * - ``DB_URL``
     - URL JDBC del database Oracle di Cineca, per esempio
       ``jdbc:oracle:thin:@(DESCRIPTION=...)`` costruito a partire dal TNS.
     - obbligatorio
   * - ``DB_USER``
     - Username per l'accesso al database Oracle.
     - obbligatorio
   * - ``DB_PASS``
     - Password per l'accesso al database Oracle.
     - obbligatorio
   * - ``DB_SCHEMA``
     - Schema SQL che contiene le tabelle di frontiera ``IE_PJ_*``.
     - obbligatorio
   * - ``EPAS_URL``
     - Indirizzo del server ePAS da cui leggere i dati.
     - obbligatorio
   * - ``EPAS_USERNAME``
     - Utente ePAS con il ruolo *Consultatore riepiloghi orari e assenze*.
     - obbligatorio
   * - ``EPAS_PASSWORD``
     - Password dell'utente ePAS.
     - obbligatorio
   * - ``REST_USERNAME``
     - Utente per l'autenticazione Basic Auth agli endpoint REST di questo servizio.
     - obbligatorio
   * - ``REST_PASSWORD``
     - Password per l'autenticazione Basic Auth agli endpoint REST di questo servizio.
     - obbligatorio
   * - ``STAMPINGS_TYPE_CODE``
     - Codice del tipo di marcatura usato per il tempo a lavoro.
     - ``N``
   * - ``DAYS_IN_THE_PAST``
     - Numero di giorni nel passato da sincronizzare, a partire da oggi.
     - ``90``
   * - ``DELETE_BEFORE_SYNC_ALL``
     - Se ``true``, la tabella ``IE_PJ_MARCATURE`` viene svuotata prima di ogni
       sincronizzazione completa.
     - ``true``

Avvio del servizio
------------------

Una volta configurato il ``.env``, avvia il servizio:

.. code-block:: bash

   docker compose up -d

Il servizio è in ascolto sulla porta ``8080``. Per aggiornarlo a una nuova versione:

.. code-block:: bash

   docker compose pull
   docker compose up -d

.. _vpn:

Uso della VPN Cisco su Linux
----------------------------

Con il client VPN Cisco AnyConnect su Ubuntu ci possono essere problemi di routing che non
permettono al container Docker di raggiungere tramite la VPN gli host del database Oracle.
Per lo sviluppo di questo servizio su Ubuntu è stato usato il client VPN **openconnect**:

.. code-block:: bash

   sudo apt install openconnect network-manager-openconnect network-manager-openconnect-gnome

La VPN si configura poi da *Impostazioni VPN → Multi-protocol VPN client (openconnect)*.
