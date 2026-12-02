Amministrazione e monitoraggio
==============================

.. _task-schedulati:

Task schedulati
---------------

Ogni giorno alle **05:30** il servizio sincronizza i dati di presenze e assenze di tutto il
personale per il periodo configurato (parametro ``DAYS_IN_THE_PAST``) e invoca le stored
procedure di caricamento definitivo.

L'elenco dei task schedulati è consultabile all'endpoint ``/actuator/scheduledtasks``.

.. _endpoint-rest:

Endpoint REST
-------------

Il servizio espone alcuni endpoint REST di amministrazione, che permettono di avviare su
richiesta nuove sincronizzazioni e altre operazioni. Gli endpoint sono protetti con Basic
Auth, con le credenziali impostate nei parametri ``REST_USERNAME`` e ``REST_PASSWORD`` (vedi
:ref:`parametri-env`).

Amministrazione (``/rest/v1/admin``)
   ``POST /syncAll``
      Sincronizza i dati di tutti gli uffici per il periodo configurato. Restituisce ``409``
      se è già in corso un'altra sincronizzazione.

   ``POST /officeMonthRecap?officeId=…&year=…&month=…``
      Sincronizza i dati di un singolo ufficio in un singolo mese.

   ``POST /loadDetails``
      Invoca le stored procedure di caricamento definitivo dei dati.

   ``DELETE /deleteAll``
      Svuota la tabella ``IE_PJ_MARCATURE``.

   ``DELETE /evictCaches``
      Svuota le cache, in particolare quella dei tipi di marcatura.

Dati del timesheet (``/rest/v1/timesheet``)
   ``GET /timeDetails``, ``GET /personTimeDetails?number=…``
      Presenze e assenze presenti nella tabella ``IE_PJ_MARCATURE``, di tutto il personale o
      di una persona individuata dalla matricola. I risultati sono paginati.

   ``GET /timeDetailTypes``
      Tipi di marcatura presenti nella tabella ``IE_PJ_MARCATURE_TIPI``.

   ``GET /logs``
      Log delle procedure di caricamento (tabella ``IE_PJ_MARCATURE_LOGS``).

   ``GET /config``
      Parametri della sincronizzazione.

   ``GET /maxId``
      Massimo id presente nella tabella ``IE_PJ_MARCATURE``.

Dati di ePAS (``/rest/v1/epas``)
   ``GET /offices``
      Uffici attivi presenti in ePAS.

   ``GET /officeMonthRecap``
      Riepilogo mensile di un ufficio, letto direttamente da ePAS.

OpenAPI e Swagger UI
--------------------

La descrizione completa delle API REST in formato *OpenAPI* è disponibile all'indirizzo
``/v3/api-docs``. All'indirizzo ``/swagger-ui/index.html`` è presente l'interfaccia web
*Swagger UI*, che descrive tutti i servizi REST e permette di effettuare le chiamate.

Metriche
--------

Il servizio esporta metriche in formato Prometheus all'endpoint ``/actuator/prometheus``. Tra
queste ci sono i tempi di sincronizzazione di tutti i dati e dei singoli uffici:

.. code-block:: text

   # HELP epas_sync_office_month_seconds Timer della sincronizzazione dei dati di un mese di un ufficio
   # TYPE epas_sync_office_month_seconds summary
   epas_sync_office_month_seconds_count{officeId="2",yearMonth="2024-01",} 1.0
   epas_sync_office_month_seconds_sum{officeId="2",yearMonth="2024-01",} 0.237913661

   # HELP epas_sync_all_time_seconds Time taken to sync all the details
   # TYPE epas_sync_all_time_seconds summary
   epas_sync_all_time_seconds_count{class="it.cnr.iit.epas.timesheet.ugovpj.service.SyncService",exception="none",method="syncAll",} 1.0
   epas_sync_all_time_seconds_sum{class="it.cnr.iit.epas.timesheet.ugovpj.service.SyncService",exception="none",method="syncAll",} 6.734464188

Sono esposti anche ``/actuator/health`` e ``/actuator/info``.
