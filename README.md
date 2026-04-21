# BiblioCluster — Système de Monitoring Bibliothèque Universitaire

## Stack Technique
- Apache Cassandra 4.1 (5 noeuds)
- Apache Spark 3.4
- Apache Hadoop HDFS 3.3
- Python 3.11 + Streamlit

## Cluster
| Noeud | IP | Rôle |
|---|---|---|
| Node1 | 192.168.95.201 | Chef projet + Seed |
| Node2 | 192.168.95.202 | Cassandra + Seed |
| Node3 | 192.168.95.203 | Spark |
| Node4 | 192.168.95.204 | HDFS |
| Node5 | 192.168.95.205 | Données + Tests |

## Membres
- M1 Daryl — Infrastructure
- M2 Emma — Cassandra
- M3 — Spark
- M4 — HDFS
- M5 — Données & Tests

## Lancer le dashboard
streamlit run dashboard/dashboard.py --server.port 8501
