from cassandra.cluster import Cluster
from cassandra import ConsistencyLevel
from faker import Faker
import uuid, random, datetime
from tqdm import tqdm

fake = Faker('fr_FR')

# Connexion à ton seul noeud pour l'instant
cluster = Cluster(['192.168.95.201'])
session = cluster.connect('bibliotheque')
session.default_consistency_level = ConsistencyLevel.ONE
# ON MET ONE au lieu de LOCAL_QUORUM car tu es seul pour l'instant

# Phase 1 : Générer les LIVRES (10 000)
CATEGORIES = ['Informatique','Mathematiques','Physique','Chimie',
              'Litterature','Histoire','Philosophie','Biologie',
              'Economie','Droit','Medecine','Langue']

insert_livre = session.prepare("""
    INSERT INTO livres (livre_id,isbn,titre,auteur,categorie,
    annee_edition,disponible,nb_exemplaires)
    VALUES (?,?,?,?,?,?,?,?)
""")

livres_ids = []
print("=== Phase 1 : Génération des livres ===")
for i in tqdm(range(10_000), desc='Livres'):
    lid = uuid.uuid4()
    livres_ids.append(lid)
    session.execute(insert_livre, (
        lid, fake.isbn13(),
        fake.sentence(nb_words=4).rstrip('.'),
        fake.name(), random.choice(CATEGORIES),
        random.randint(1990,2024), True, random.randint(1,8)
    ))

# Phase 2 : Générer les ETUDIANTS (5 000)
FILIERES = ['Informatique','Genie Civil','Medecine','Droit',
            'Economie','Physique','Chimie','Maths']

insert_etud = session.prepare("""
    INSERT INTO etudiants (etudiant_id,nom,prenom,filiere,
    annee_etude,email,date_inscription)
    VALUES (?,?,?,?,?,?,?)
""")

etudiants_ids = []
print("=== Phase 2 : Génération des étudiants ===")
for i in tqdm(range(5_000), desc='Etudiants'):
    eid = uuid.uuid4()
    etudiants_ids.append(eid)
    session.execute(insert_etud, (
        eid, fake.last_name(), fake.first_name(),
        random.choice(FILIERES), random.randint(1,5),
        fake.email(),
        fake.date_time_between(start_date='-4y', end_date='now')
    ))

# Phase 3 : Générer les EMPRUNTS
insert_emprunt = session.prepare("""
    INSERT INTO emprunts (livre_id,annee_mois,emprunt_id,etudiant_id,
    date_emprunt,date_retour,duree_jours,statut)
    VALUES (?,?,now(),?,?,?,?,?)
""")

insert_emprunt_etud = session.prepare("""
    INSERT INTO emprunts_par_etudiant (etudiant_id,annee_mois,emprunt_id,
    livre_id,titre_livre,date_emprunt,statut)
    VALUES (?,?,now(),?,?,?,?)
""")

# 500 000 emprunts pour commencer (~500 Mo - 1 Go)
# On montera à 2M ensuite
NB_EMPRUNTS = 500_000

print(f"=== Phase 3 : Génération de {NB_EMPRUNTS:,} emprunts ===")
for i in tqdm(range(NB_EMPRUNTS), desc='Emprunts', unit_scale=True):
    liv_id = random.choice(livres_ids)
    etu_id = random.choice(etudiants_ids)
    d_emp = fake.date_time_between(start_date='-2y', end_date='now')
    duree = random.choice([7, 14, 21, 30])
    d_ret = d_emp + datetime.timedelta(days=duree)
    statut = 'rendu' if d_ret < datetime.datetime.now() else 'emprunte'
    mois = d_emp.strftime('%Y-%m')

    session.execute_async(insert_emprunt, (
        liv_id, mois, etu_id, d_emp, d_ret, duree, statut
    ))
    session.execute_async(insert_emprunt_etud, (
        etu_id, mois, liv_id, 'Titre livre', d_emp, statut
    ))

print(f'=== Terminé ! {NB_EMPRUNTS:,} emprunts injectés ===')
cluster.shutdown()
