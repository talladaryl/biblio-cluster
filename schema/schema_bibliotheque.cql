CREATE KEYSPACE IF NOT EXISTS bibliotheque
WITH REPLICATION = {
  'class': 'NetworkTopologyStrategy',
  'DC_Biblio': 3
};

USE bibliotheque;

CREATE TABLE IF NOT EXISTS emprunts (
    livre_id UUID,
    annee_mois TEXT,
    emprunt_id TIMEUUID,
    etudiant_id UUID,
    date_emprunt TIMESTAMP,
    date_retour TIMESTAMP,
    duree_jours INT,
    statut TEXT,
    PRIMARY KEY ((livre_id, annee_mois), emprunt_id)
) WITH CLUSTERING ORDER BY (emprunt_id DESC);

CREATE TABLE IF NOT EXISTS emprunts_par_etudiant (
    etudiant_id UUID,
    annee_mois TEXT,
    emprunt_id TIMEUUID,
    livre_id UUID,
    titre_livre TEXT,
    date_emprunt TIMESTAMP,
    statut TEXT,
    PRIMARY KEY ((etudiant_id, annee_mois), emprunt_id)
) WITH CLUSTERING ORDER BY (emprunt_id DESC);

CREATE TABLE IF NOT EXISTS livres (
    livre_id UUID PRIMARY KEY,
    isbn TEXT,
    titre TEXT,
    auteur TEXT,
    categorie TEXT,
    annee_edition INT,
    disponible BOOLEAN,
    nb_exemplaires INT
);

CREATE TABLE IF NOT EXISTS etudiants (
    etudiant_id UUID PRIMARY KEY,
    nom TEXT,
    prenom TEXT,
    filiere TEXT,
    annee_etude INT,
    email TEXT,
    date_inscription TIMESTAMP
);
