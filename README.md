# ePAS - UGov PJ UWeb  Timesheet
## ePAS - UGov PJ UWeb Timesheet - Integration service

[![Supported JVM Versions](https://img.shields.io/badge/JVM-25-brightgreen.svg?style=for-the-badge&logo=Java)](https://openjdk.java.net/install/)
[![Documentazione](https://img.shields.io/badge/docs-github.io-blue.svg?style=for-the-badge)](https://consiglionazionaledellericerche.github.io/epas-ugov-pj-timesheet/)

*ePAS - UGov PJ UWeb Timesheet* è il servizio che permette di esportare le informazioni presenti in
[ePAS](https://consiglionazionaledellericerche.github.io/epas/) nelle modalità e formato previsti dal sistema di rendicontazione dei timesheet di Cineca denominato *UGov PJ UWeb Timesheet Intime*.

In particolare permette di esportare le informazioni sul tempo a lavoro e le assenze del personale
presente in ePAS in una finestra di tempo configurabile.
Queste informazioni su tempo a lavoro e assenze sono poi utilizzate dall'applicativo Cineca per
guidare gli utenti nella compilazione dei timesheet tenendo in considerazione vincoli e
suggerimenti che derivano da questi dati.

Il software è distribuito come immagine [Docker](https://docker.com) 
configurata per accedere a scadenza regolare via REST alle informazioni di ePAS ed inserirle
nelle tabelle di frontiera Oracle di UGov Pj UWeb Timesheet Intime.

## 📖 Documentazione

La documentazione completa è disponibile su
**https://consiglionazionaledellericerche.github.io/epas-ugov-pj-timesheet/**:

- configurazione di ePAS (utente per le API REST e mapping delle tipologie di assenza);
- installazione con Docker Compose e parametri del file `.env`;
- endpoint REST di amministrazione, OpenAPI e Swagger UI;
- task schedulati e metriche Prometheus.

I sorgenti della documentazione sono nella cartella [docs](docs/).

## 🚀 Avvio rapido

Scarica il [docker-compose.yml](docker-compose.yml) ed il [.env](.env) di esempio:

```
curl --remote-name-all https://raw.githubusercontent.com/consiglionazionaledellericerche/epas-ugov-pj-timesheet/main/{docker-compose.yml,.env}
```

Imposta nel `.env` i parametri per la connessione al db Oracle di Cineca e per l'accesso
all'API REST di ePAS, quindi avvia il servizio:

```
docker compose up -d
```

## 👏 Come Contribuire 

E' possibile contribuire a questo progetto utilizzando le modalità standard della comunità opensource 
(issue + pull request) e siamo grati alla comunità per ogni contribuito a correggere bug e miglioramenti.

## 📄 Licenza

ePAS - UGov PJ UWeb  Timesheet è concesso in licenza GNU AFFERO GENERAL PUBLIC LICENSE, come si trova 
nel file [LICENSE][l].

[l]: https://github.com/consiglionazionaledellericerche/epas-ugov-pj-timesheet/blob/main/LICENSE
