Introduzione
============

Il servizio esporta il tempo a lavoro e le assenze del personale presente in ePAS, in una
finestra di tempo configurabile. Queste informazioni sono poi usate dall'applicativo Cineca per
guidare gli utenti nella compilazione dei timesheet, tenendo conto dei vincoli e dei
suggerimenti che derivano da questi dati.

Funzionamento
-------------

UGov PJ UWeb Timesheet prevede che il tempo a lavoro e le assenze siano inseriti in una tabella
di frontiera *Oracle*. Il servizio:

#. legge via REST da ePAS i riepiloghi mensili di presenze e assenze di tutti gli uffici attivi;
#. scrive i dati nella tabella di frontiera ``IE_PJ_MARCATURE`` del database Oracle di Cineca;
#. invoca le stored procedure ``IE_PJ.TS_P_CARICA_MARCATURE`` e
   ``IE_PJ.TS_P_CARICA_MARCATURE_JOB``, che effettuano il caricamento definitivo dei dati in
   UGov PJ.

La sincronizzazione viene eseguita automaticamente ogni giorno (vedi
:ref:`task-schedulati`) e può essere avviata anche su richiesta tramite gli
:ref:`endpoint REST di amministrazione <endpoint-rest>`.

Distribuzione
-------------

Il software è distribuito come immagine `Docker <https://www.docker.com>`_ pubblicata su
GitHub Container Registry:

.. code-block:: text

   ghcr.io/consiglionazionaledellericerche/epas-ugov-pj-timesheet

Il tag ``latest`` corrisponde all'ultima versione del branch ``main``, mentre per ogni
`release <https://github.com/consiglionazionaledellericerche/epas-ugov-pj-timesheet/releases>`_
è disponibile un tag con il numero di versione (per esempio ``v0.3.1``).

Licenza
-------

ePAS - UGov PJ UWeb Timesheet è concesso in licenza GNU Affero General Public License, come
indicato nel file
`LICENSE <https://github.com/consiglionazionaledellericerche/epas-ugov-pj-timesheet/blob/main/LICENSE>`_.
