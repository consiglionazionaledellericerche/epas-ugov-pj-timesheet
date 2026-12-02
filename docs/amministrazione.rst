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

Gli endpoint sono raggruppati in tre aree:

``/rest/v1/admin``
   Operazioni di amministrazione: sincronizzazione di tutti gli uffici o di un singolo ufficio
   in un mese, caricamento definitivo dei dati tramite le stored procedure, svuotamento della
   tabella ``IE_PJ_MARCATURE`` e delle cache.

``/rest/v1/timesheet``
   Consultazione dei dati presenti nelle tabelle di frontiera: presenze e assenze, tipi di
   marcatura, log delle procedure di caricamento e parametri della sincronizzazione.

``/rest/v1/epas``
   Consultazione dei dati letti direttamente da ePAS: uffici attivi e riepiloghi mensili.

L'elenco completo degli endpoint, con parametri e risposte, è nel
`riferimento delle API REST <api/index.html>`_. La pagina è generata automaticamente dalla
specifica OpenAPI del servizio a ogni modifica del codice, quindi corrisponde sempre al
branch ``main``.

OpenAPI e Swagger UI
--------------------

Il servizio in esecuzione espone la descrizione completa delle API REST in formato *OpenAPI*
all'indirizzo ``/v3/api-docs``. All'indirizzo ``/swagger-ui/index.html`` è presente l'interfaccia web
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
