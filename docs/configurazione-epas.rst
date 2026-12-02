Configurazione di ePAS
======================

Utente per l'accesso alle API REST
----------------------------------

Il servizio legge i dati da ePAS tramite le API REST. In ePAS è necessario creare un utente con
il ruolo di sistema *Consultatore riepiloghi orari e assenze*. Le credenziali di questo utente
vanno poi indicate nella configurazione del servizio (parametri ``EPAS_USERNAME`` ed
``EPAS_PASSWORD``, vedi :ref:`parametri-env`).

Mapping delle tipologie di assenza
----------------------------------

UGov PJ Timesheet raggruppa le assenze in alcune tipologie. Nel caso del CNR è stato deciso di
usare solo queste due:

``T``
   Missione / Trasferta

``X``
   Assenze

Per questo in ePAS ogni codice di assenza ha il campo **External Id**, che indica la tipologia
Cineca con cui esportare quel codice.

Per il CNR tutte le assenze sono considerate di tipo ``X``: è il valore usato per i codici
di assenza che non hanno l'*External Id* impostato. Per le missioni e le trasferte è invece
necessario impostare l'*External Id* al valore ``T`` nei relativi codici di assenza, per
esempio ``92``, ``92M``, ``92E`` e ``92RE``.

Le assenze di tipo ``X`` vengono esportate con un'etichetta del tipo
``codice - descrizione codice``, che permette di identificare l'assenza.
