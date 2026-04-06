"""
seed.py
Remplit la base de données avec les filières, métiers et compétences.
A lancer UNE SEULE FOIS depuis le dossier backend :
    python data/seed.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)


FILIERES = [
    {
        "sigle": "GLAR", "numero": 1, "couleur": "#00f5d4", "icone": "fas fa-code",
        "nom": "Génie Logiciel & Administration Réseau",
        "description": "Le GLAR forme des techniciens et ingénieurs polyvalents capables de concevoir des logiciels, développer des applications web, mobiles et systèmes, tout en maîtrisant la gestion et la sécurisation des infrastructures réseau. C'est l'une des formations les plus demandées sur le marché du travail tech."
    },
    {
        "sigle": "RT", "numero": 2, "couleur": "#ff6b35", "icone": "fas fa-broadcast-tower",
        "nom": "Réseaux & Télécommunications",
        "description": "La filière RT forme des ingénieurs et techniciens spécialisés dans la conception, le déploiement et la gestion des réseaux informatiques et des systèmes de télécommunications modernes. Du réseau d'entreprise à la fibre optique, du WiFi 6 à la 5G."
    },
    {
        "sigle": "RH", "numero": 3, "couleur": "#c77dff", "icone": "fas fa-users-cog",
        "nom": "Ressources Humaines",
        "description": "La filière RH forme des professionnels capables de gérer le capital humain d'une organisation : recrutement, formation, paie, droit social, SIRH et développement organisationnel. Les RH modernes utilisent des outils digitaux avancés et jouent un rôle stratégique."
    },
]


METIERS = {
    "GLAR": [
        {
            "slug": "developpeur-front-end", "titre": "Développeur Front-End",
            "categorie": "Dev", "icone": "fab fa-html5", "couleur": "#38bdf8",
            "niveau": "debutant",
            "salaire": "400 000 – 900 000 FCFA/mois",
            "secteurs": "Agences web, startups, freelance, grandes entreprises",
            "description": "Crée les interfaces visuelles des sites et applications web. Transforme des maquettes graphiques en interfaces fonctionnelles avec HTML, CSS et JavaScript. Maîtrise des frameworks modernes comme React ou Vue.js. Premier métier accessible aux débutants car les résultats sont immédiatement visibles.",
            "competences": ["HTML5", "CSS3", "JavaScript", "React", "Vue.js", "Git", "Figma", "Responsive Design"]
        },
        {
            "slug": "developpeur-back-end", "titre": "Développeur Back-End",
            "categorie": "Dev", "icone": "fas fa-server", "couleur": "#4ade80",
            "niveau": "intermediaire",
            "salaire": "450 000 – 1 000 000 FCFA/mois",
            "secteurs": "Entreprises tech, banques, télécoms, startups",
            "description": "Gère la logique serveur, les bases de données et les APIs. Il s'assure que les données sont bien sauvegardées, sécurisées et correctement transmises. Avec Python et FastAPI, tu es déjà sur la bonne voie. Node.js, PHP, Java et Go sont aussi très utilisés dans l'industrie.",
            "competences": ["Python", "FastAPI", "Node.js", "SQL/MySQL", "API REST", "Docker", "Git", "Redis"]
        },
        {
            "slug": "developpeur-full-stack", "titre": "Développeur Full-Stack",
            "categorie": "Dev", "icone": "fas fa-layer-group", "couleur": "#a78bfa",
            "niveau": "intermediaire",
            "salaire": "500 000 – 1 200 000 FCFA/mois",
            "secteurs": "Startups, freelance, agences web, ESN",
            "description": "Maîtrise à la fois le front-end et le back-end. Peut développer une application complète de A à Z, seul ou en équipe. Très recherché en startup et freelance car il peut gérer un projet entier sans dépendre d'une équipe spécialisée.",
            "competences": ["HTML/CSS/JS", "React ou Vue", "Node.js", "BDD SQL", "API REST", "Git", "Docker", "Déploiement"]
        },
        {
            "slug": "developpeur-mobile", "titre": "Développeur Mobile",
            "categorie": "Dev", "icone": "fas fa-mobile-alt", "couleur": "#fb923c",
            "niveau": "intermediaire",
            "salaire": "450 000 – 1 100 000 FCFA/mois",
            "secteurs": "Startups mobile, agences, grandes entreprises",
            "description": "Conçoit des applications pour iOS et Android. Flutter et React Native permettent de cibler les deux plateformes avec un seul code source. Swift et Kotlin restent incontournables pour les applications natives à haute performance.",
            "competences": ["Flutter", "Dart", "React Native", "JavaScript", "Firebase", "Swift", "Kotlin", "Git"]
        },
        {
            "slug": "developpeur-ia-ml", "titre": "Développeur IA / ML",
            "categorie": "Data & IA", "icone": "fas fa-robot", "couleur": "#22d3ee",
            "niveau": "avance",
            "salaire": "700 000 – 2 500 000 FCFA/mois",
            "secteurs": "Labs IA, grandes entreprises, startups IA, recherche",
            "description": "Crée des modèles d'intelligence artificielle et les intègre dans des applications réelles : classification, NLP, computer vision. L'un des métiers les plus demandés et mieux payés actuellement dans la tech mondiale.",
            "competences": ["Python", "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy", "Jupyter", "Mathématiques"]
        },
        {
            "slug": "data-scientist", "titre": "Data Scientist",
            "categorie": "Data & IA", "icone": "fas fa-chart-line", "couleur": "#facc15",
            "niveau": "avance",
            "salaire": "700 000 – 2 000 000 FCFA/mois",
            "secteurs": "Banques, assurances, e-commerce, santé, recherche",
            "description": "Analyse des données complexes pour en extraire des insights stratégiques et créer des modèles prédictifs. Il se situe à l'intersection des mathématiques, des statistiques et du code.",
            "competences": ["Python", "R", "Statistiques", "Machine Learning", "SQL", "Matplotlib", "Seaborn", "Pandas"]
        },
        {
            "slug": "data-analyst", "titre": "Data Analyst",
            "categorie": "Data & IA", "icone": "fas fa-chart-bar", "couleur": "#34d399",
            "niveau": "debutant",
            "salaire": "350 000 – 800 000 FCFA/mois",
            "secteurs": "Marketing, finance, RH, e-commerce, toutes entreprises",
            "description": "Transforme les données brutes en tableaux de bord et rapports pour aider à la prise de décision. L'un des métiers les plus accessibles aux débutants dans le monde de la data.",
            "competences": ["SQL", "Excel", "Power BI", "Tableau", "Google Data Studio", "Python (base)", "Statistiques"]
        },
        {
            "slug": "data-engineer", "titre": "Data Engineer",
            "categorie": "Data & IA", "icone": "fas fa-database", "couleur": "#e879f9",
            "niveau": "avance",
            "salaire": "700 000 – 1 800 000 FCFA/mois",
            "secteurs": "Grandes entreprises, banques, télécoms",
            "description": "Construit les pipelines et infrastructures qui permettent de collecter, stocker et traiter de grandes quantités de données. Sans lui, le data scientist n'a pas de données propres à analyser.",
            "competences": ["Python", "SQL", "Apache Spark", "Hadoop", "Airflow", "Cloud AWS/GCP", "ETL", "Kafka"]
        },
        {
            "slug": "ingenieur-devops", "titre": "Ingénieur DevOps",
            "categorie": "Cloud & DevOps", "icone": "fas fa-infinity", "couleur": "#f97316",
            "niveau": "avance",
            "salaire": "700 000 – 2 000 000 FCFA/mois",
            "secteurs": "Startups scale-up, grandes entreprises, cloud providers",
            "description": "Fait le lien entre les équipes dev et les équipes ops. Automatise les déploiements, configure les pipelines CI/CD et gère les infrastructures cloud. Docker et Kubernetes sont ses meilleurs amis.",
            "competences": ["Docker", "Kubernetes", "Jenkins", "GitLab CI", "Terraform", "AWS/Azure/GCP", "Linux", "Git"]
        },
        {
            "slug": "architecte-cloud", "titre": "Architecte Cloud",
            "categorie": "Cloud & DevOps", "icone": "fas fa-cloud", "couleur": "#38bdf8",
            "niveau": "avance",
            "salaire": "1 000 000 – 3 000 000 FCFA/mois",
            "secteurs": "Grandes entreprises, cabinets de conseil, cloud providers",
            "description": "Conçoit la stratégie cloud d'une organisation : quels services utiliser, comment les interconnecter, optimiser les coûts et garantir la sécurité et la scalabilité.",
            "competences": ["AWS", "Azure", "Google Cloud", "Terraform", "Architecture distribuée", "Microservices", "Sécurité cloud"]
        },
        {
            "slug": "ingenieur-cybersecurite", "titre": "Ingénieur Cybersécurité",
            "categorie": "Sécurité", "icone": "fas fa-shield-alt", "couleur": "#ef4444",
            "niveau": "avance",
            "salaire": "700 000 – 2 000 000 FCFA/mois",
            "secteurs": "Banques, télécoms, gouvernements, cabinets de conseil sécu",
            "description": "Protège les systèmes informatiques contre les cyberattaques. Évalue les risques, met en place des protections et répond aux incidents de sécurité.",
            "competences": ["Pentest", "SIEM", "Cryptographie", "Forensics", "ISO 27001", "Firewalls", "IDS/IPS", "Reverse Engineering"]
        },
        {
            "slug": "ethical-hacker", "titre": "Ethical Hacker / Pentester",
            "categorie": "Sécurité", "icone": "fas fa-user-secret", "couleur": "#dc2626",
            "niveau": "avance",
            "salaire": "600 000 – 2 500 000 FCFA/mois",
            "secteurs": "Cabinets sécu, bug bounty, freelance, gouvernements",
            "description": "Teste la sécurité des systèmes légalement pour identifier les failles avant les vrais attaquants. Nécessite des bases solides en réseau, systèmes et programmation.",
            "competences": ["Kali Linux", "Metasploit", "Burp Suite", "Nmap", "Wireshark", "Python scripting", "OWASP"]
        },
        {
            "slug": "administrateur-systeme", "titre": "Administrateur Système",
            "categorie": "Réseau & Infra", "icone": "fas fa-terminal", "couleur": "#94a3b8",
            "niveau": "intermediaire",
            "salaire": "400 000 – 1 000 000 FCFA/mois",
            "secteurs": "Toutes entreprises, administrations, hôpitaux, banques",
            "description": "Gère les serveurs, systèmes d'exploitation et ressources informatiques. Linux est incontournable. Bash scripting et automatisation font partie du quotidien.",
            "competences": ["Linux", "Windows Server", "Bash/Shell", "Active Directory", "Virtualisation VMware", "Monitoring", "Backup"]
        },
        {
            "slug": "ingenieur-reseau-glar", "titre": "Ingénieur Réseau",
            "categorie": "Réseau & Infra", "icone": "fas fa-project-diagram", "couleur": "#60a5fa",
            "niveau": "intermediaire",
            "salaire": "450 000 – 1 200 000 FCFA/mois",
            "secteurs": "Télécoms, entreprises, ISP, armée, administrations",
            "description": "Conçoit, installe et maintient les infrastructures réseau. Configure routeurs, switches, firewalls et VPN. Les certifications Cisco (CCNA puis CCNP) sont très valorisées.",
            "competences": ["TCP/IP", "Cisco IOS", "Routage/Switching", "VPN", "Firewalls", "VLAN", "Wi-Fi", "IPv6"]
        },
        {
            "slug": "developpeur-freelance", "titre": "Développeur Freelance",
            "categorie": "Gestion & Management", "icone": "fas fa-laptop", "couleur": "#fbbf24",
            "niveau": "debutant",
            "salaire": "Variable : 50 000 à 5 000 000+ FCFA/mois",
            "secteurs": "Partout dans le monde, remote ou local",
            "description": "Travaille pour plusieurs clients de façon indépendante. Gère ses propres projets, ses prix et son agenda. Avec un bon portfolio, tu peux commencer en freelance dès ta première année.",
            "competences": ["Dev Web/Mobile", "Gestion de projet", "Relation client", "Devis & facturation", "Portfolio", "Auto-formation"]
        },
        {
            "slug": "scrum-master", "titre": "Scrum Master / Chef Projet IT",
            "categorie": "Gestion & Management", "icone": "fas fa-tasks", "couleur": "#a3e635",
            "niveau": "intermediaire",
            "salaire": "500 000 – 1 500 000 FCFA/mois",
            "secteurs": "ESN, startups, banques, toutes grandes organisations IT",
            "description": "Facilite le travail des équipes de développement en suivant la méthode Scrum. Organise les sprints, les réunions, résout les obstacles et assure la communication entre équipes et clients.",
            "competences": ["Agile/Scrum", "Kanban", "Jira", "Confluence", "Communication", "Leadership", "Planning", "Gestion des risques"]
        },
        {
            "slug": "sre-site-reliability", "titre": "SRE — Site Reliability Engineer",
            "categorie": "Cloud & DevOps", "icone": "fas fa-cogs", "couleur": "#67e8f9",
            "niveau": "avance",
            "salaire": "900 000 – 2 500 000 FCFA/mois",
            "secteurs": "GAFAM, grandes startups, cloud providers",
            "description": "Assure la fiabilité, la disponibilité et les performances des systèmes en production. Mélange ingénierie logicielle et opérations. Né chez Google, ce rôle est de plus en plus présent.",
            "competences": ["Python", "Go", "Linux", "Prometheus/Grafana", "Kubernetes", "CI/CD", "SLA/SLO", "Incident Management"]
        },
        {
            "slug": "developpeur-blockchain", "titre": "Développeur Blockchain",
            "categorie": "Dev", "icone": "fas fa-cubes", "couleur": "#a78bfa",
            "niveau": "avance",
            "salaire": "800 000 – 3 000 000 FCFA/mois",
            "secteurs": "Entreprises Web3, DeFi, NFT, finance décentralisée",
            "description": "Développe des applications décentralisées (DApps), des smart contracts et des protocoles blockchain. Secteur de niche mais qui paie très bien.",
            "competences": ["Solidity", "Web3.js", "Ethers.js", "JavaScript", "Ethereum", "IPFS", "Hardhat", "Cryptographie"]
        },
        {
            "slug": "architecte-logiciel", "titre": "Architecte Logiciel",
            "categorie": "Dev", "icone": "fas fa-sitemap", "couleur": "#f9a8d4",
            "niveau": "avance",
            "salaire": "1 200 000 – 3 500 000 FCFA/mois",
            "secteurs": "Grandes entreprises, GAFAM, startups scale-up",
            "description": "Définit la structure technique globale d'un système : comment les composants communiquent, quels patterns utiliser, comment rendre le système scalable et maintenable.",
            "competences": ["Design Patterns", "Microservices", "Event-Driven", "UML", "Cloud Architecture", "DDD", "API Design"]
        },
        {
            "slug": "ingenieur-logiciel", "titre": "Ingénieur Logiciel",
            "categorie": "Dev", "icone": "fas fa-code-branch", "couleur": "#f472b6",
            "niveau": "avance",
            "salaire": "800 000 – 2 000 000 FCFA/mois",
            "secteurs": "GAFAM, télécoms, fintech, grandes entreprises",
            "description": "Conçoit des systèmes logiciels complexes avec une attention particulière à l'architecture, la performance et la maintenabilité.",
            "competences": ["Algorithmique avancée", "Design Patterns", "C++", "Java", "Tests unitaires", "CI/CD", "Architecture logicielle"]
        },
    ],
    "RT": [
        {
            "slug": "ingenieur-reseau-rt", "titre": "Ingénieur Réseau",
            "categorie": "Réseau", "icone": "fas fa-project-diagram", "couleur": "#ff6b35",
            "niveau": "intermediaire",
            "salaire": "450 000 – 1 200 000 FCFA/mois",
            "secteurs": "Télécoms, entreprises, ISP, armée",
            "description": "Conçoit, installe et maintient les infrastructures réseau LAN/WAN. Configure routeurs, switches, OSPF, BGP, firewalls. La certification CCNA est le point d'entrée.",
            "competences": ["Cisco", "TCP/IP", "OSPF/BGP", "VPN IPSec", "VLAN", "QoS", "ACL", "IPv6"]
        },
        {
            "slug": "ingenieur-5g-mobile", "titre": "Ingénieur 5G / Mobile",
            "categorie": "Télécoms", "icone": "fas fa-signal", "couleur": "#f97316",
            "niveau": "avance",
            "salaire": "700 000 – 1 800 000 FCFA/mois",
            "secteurs": "Opérateurs télécom, Huawei, Ericsson, Nokia",
            "description": "Déploie et optimise les réseaux mobiles 4G/5G. Planification radio, dimensionnement, optimisation RF. La 5G est en plein déploiement mondial.",
            "competences": ["5G NR", "LTE", "RF Planning", "Ericsson", "Huawei", "MIMO", "Core Network", "Drive Test"]
        },
        {
            "slug": "ingenieur-fibres-optiques", "titre": "Ingénieur Fibres Optiques",
            "categorie": "Télécoms", "icone": "fas fa-ethernet", "couleur": "#fb923c",
            "niveau": "intermediaire",
            "salaire": "450 000 – 1 000 000 FCFA/mois",
            "secteurs": "ISP, opérateurs, sociétés de travaux publics",
            "description": "Conçoit et déploie les réseaux fibre optique FTTH, FTTB, backbone. Réalise les soudures, mesures OTDR, installe les équipements passifs et actifs.",
            "competences": ["GPON", "FTTH", "Soudure laser", "OTDR", "Cisco DWDM", "Autocad", "Documentation réseau"]
        },
        {
            "slug": "ingenieur-voip", "titre": "Ingénieur VoIP / Téléphonie",
            "categorie": "Télécoms", "icone": "fas fa-phone-alt", "couleur": "#fbbf24",
            "niveau": "intermediaire",
            "salaire": "400 000 – 900 000 FCFA/mois",
            "secteurs": "Entreprises, call centers, opérateurs télécom",
            "description": "Déploie les systèmes de téléphonie sur IP, configure les IPBX, gère la qualité de service des flux voix. Asterisk et FreePBX sont les solutions les plus utilisées.",
            "competences": ["SIP", "Asterisk", "FreePBX", "RTP", "QoS", "Codec", "ISDN", "Linux"]
        },
        {
            "slug": "administrateur-reseau", "titre": "Administrateur Réseau",
            "categorie": "Réseau", "icone": "fas fa-network-wired", "couleur": "#60a5fa",
            "niveau": "debutant",
            "salaire": "350 000 – 800 000 FCFA/mois",
            "secteurs": "Toutes entreprises, administrations publiques",
            "description": "Gère et surveille les équipements réseau au quotidien. Configure SNMP, gère les sauvegardes des configs, résout les incidents réseau.",
            "competences": ["SNMP", "Wireshark", "VPN", "VLAN", "Cisco CLI", "Windows Server", "Monitoring Nagios"]
        },
        {
            "slug": "ingenieur-sdwan", "titre": "Ingénieur SD-WAN",
            "categorie": "Cloud & Réseau", "icone": "fas fa-cloud-upload-alt", "couleur": "#38bdf8",
            "niveau": "avance",
            "salaire": "700 000 – 1 600 000 FCFA/mois",
            "secteurs": "Grandes entreprises, cloud providers, intégrateurs",
            "description": "Spécialiste des réseaux définis par logiciel (SDN) et de la virtualisation des fonctions réseau (NFV). Le SD-WAN remplace les liaisons MPLS par des architectures cloud-first.",
            "competences": ["SD-WAN", "SDN", "NFV", "Cisco Viptela", "VMware NSX", "OpenFlow", "Cloud Azure/AWS"]
        },
        {
            "slug": "analyste-soc-noc", "titre": "Analyste SOC / NOC",
            "categorie": "Sécurité Réseau", "icone": "fas fa-eye", "couleur": "#ef4444",
            "niveau": "intermediaire",
            "salaire": "400 000 – 900 000 FCFA/mois",
            "secteurs": "Banques, télécoms, centres SOC/NOC",
            "description": "Surveille en temps réel les systèmes réseau depuis un centre opérationnel. Détecte les comportements suspects, répond aux incidents.",
            "competences": ["SIEM Splunk", "Analyse logs", "Réseau TCP/IP", "Gestion incidents", "Linux", "Veille sécu"]
        },
        {
            "slug": "ingenieur-wifi", "titre": "Ingénieur WiFi / Sans-Fil",
            "categorie": "Réseau", "icone": "fas fa-wifi", "couleur": "#a3e635",
            "niveau": "intermediaire",
            "salaire": "400 000 – 950 000 FCFA/mois",
            "secteurs": "Entreprises, hôpitaux, aéroports, universités",
            "description": "Déploie et optimise les réseaux WiFi dans les bâtiments et espaces publics. Le WiFi 6/6E apporte des gains majeurs en performance.",
            "competences": ["WiFi 6/6E", "802.11ax", "Cisco WLC", "Aruba", "RF Survey", "Ekahau", "WPA3"]
        },
        {
            "slug": "ingenieur-data-center", "titre": "Ingénieur Data Center",
            "categorie": "Cloud & Réseau", "icone": "fas fa-server", "couleur": "#67e8f9",
            "niveau": "intermediaire",
            "salaire": "450 000 – 1 100 000 FCFA/mois",
            "secteurs": "Data centers, cloud providers, banques, opérateurs",
            "description": "Gère les centres de données physiques : baies de serveurs, câblage, refroidissement, alimentation électrique, SAN.",
            "competences": ["Colocation", "SAN/NAS", "Virtualisation", "Refroidissement", "DCIM", "Redondance N+1", "PUE"]
        },
        {
            "slug": "ingenieur-iot", "titre": "Ingénieur IoT",
            "categorie": "Télécoms", "icone": "fas fa-microchip", "couleur": "#e879f9",
            "niveau": "avance",
            "salaire": "550 000 – 1 400 000 FCFA/mois",
            "secteurs": "Industries, smart cities, agri-tech, santé connectée",
            "description": "Conçoit des systèmes IoT connectés. Maîtrise les protocoles de communication basse consommation (LoRaWAN, NB-IoT, Zigbee).",
            "competences": ["LoRaWAN", "MQTT", "NB-IoT", "Zigbee", "Arduino", "Raspberry Pi", "AWS IoT", "Edge Computing"]
        },
        {
            "slug": "ingenieur-satellite", "titre": "Ingénieur Satellite / VSAT",
            "categorie": "Télécoms", "icone": "fas fa-satellite", "couleur": "#a78bfa",
            "niveau": "avance",
            "salaire": "600 000 – 1 800 000 FCFA/mois",
            "secteurs": "ISP satellites, gouvernements, secteur minier",
            "description": "Conçoit et déploie des liaisons satellite VSAT. Avec l'arrivée de Starlink, ce secteur est en pleine transformation. Très présent en Afrique.",
            "competences": ["VSAT", "DVB-S2X", "iDirect", "Ku-band", "Ka-band", "Link Budget", "Beam Planning"]
        },
        {
            "slug": "consultant-reseau", "titre": "Consultant Réseau / Avant-Vente",
            "categorie": "Réseau", "icone": "fas fa-handshake", "couleur": "#f9a8d4",
            "niveau": "intermediaire",
            "salaire": "600 000 – 1 500 000 FCFA/mois",
            "secteurs": "Cabinets de conseil IT, intégrateurs réseau",
            "description": "Conseille les entreprises sur leurs choix réseau, rédige les offres techniques et accompagne les projets d'infrastructure.",
            "competences": ["Analyse des besoins", "Rédaction technique", "Cisco/Huawei", "Avant-vente", "Offres commerciales"]
        },
    ],
    "RH": [
        {
            "slug": "charge-recrutement", "titre": "Chargé de Recrutement",
            "categorie": "Recrutement", "icone": "fas fa-user-plus", "couleur": "#c77dff",
            "niveau": "debutant",
            "salaire": "300 000 – 700 000 FCFA/mois",
            "secteurs": "Toutes entreprises, cabinets de recrutement",
            "description": "Identifie, attire et sélectionne les meilleurs talents. Rédige les offres, gère les candidatures sur ATS, conduit les entretiens.",
            "competences": ["Sourcing", "ATS (Talentlink)", "Entretiens", "LinkedIn Recruiter", "Job Boards", "GPEC"]
        },
        {
            "slug": "talent-acquisition-manager", "titre": "Talent Acquisition Manager",
            "categorie": "Recrutement", "icone": "fas fa-star", "couleur": "#a855f7",
            "niveau": "intermediaire",
            "salaire": "500 000 – 1 200 000 FCFA/mois",
            "secteurs": "Grandes entreprises, scale-ups tech",
            "description": "Définit la stratégie de marque employeur, déploie le sourcing international, construit des pipelines de talents et optimise les processus de recrutement.",
            "competences": ["Marque employeur", "LinkedIn Recruiter", "Data recrutement", "Inbound Recruiting", "Employer Branding"]
        },
        {
            "slug": "responsable-formation", "titre": "Responsable Formation",
            "categorie": "Formation & Développement", "icone": "fas fa-chalkboard-teacher", "couleur": "#e879f9",
            "niveau": "intermediaire",
            "salaire": "400 000 – 900 000 FCFA/mois",
            "secteurs": "Entreprises, organismes de formation, universités",
            "description": "Conçoit et gère les plans de développement des compétences, déploie des solutions e-learning, suit les budgets de formation.",
            "competences": ["Plan de formation", "LMS Moodle", "E-learning", "GPEC", "Ingénierie pédagogique", "Budget formation"]
        },
        {
            "slug": "gestionnaire-paie", "titre": "Gestionnaire Paie & Admin",
            "categorie": "Administration RH", "icone": "fas fa-file-invoice-dollar", "couleur": "#f472b6",
            "niveau": "debutant",
            "salaire": "280 000 – 600 000 FCFA/mois",
            "secteurs": "Toutes entreprises, cabinets de paie",
            "description": "Calcule et traite les salaires, gère les cotisations sociales, les contrats de travail et les dossiers du personnel.",
            "competences": ["SAGE Paie", "CNSS", "IRPP", "Contrats travail", "Droit social", "Excel", "Déclarations sociales"]
        },
        {
            "slug": "juriste-droit-social", "titre": "Juriste Droit Social",
            "categorie": "Administration RH", "icone": "fas fa-balance-scale", "couleur": "#fb923c",
            "niveau": "avance",
            "salaire": "450 000 – 1 000 000 FCFA/mois",
            "secteurs": "Entreprises, cabinets juridiques, administrations",
            "description": "Conseille sur les aspects juridiques du droit du travail, gère les contentieux, rédige les contrats, négocie avec les partenaires sociaux.",
            "competences": ["Droit du travail", "Code du travail", "Contentieux", "Négociation", "OHADA", "Syndicats"]
        },
        {
            "slug": "directeur-rh", "titre": "DRH — Directeur RH",
            "categorie": "Direction & Stratégie", "icone": "fas fa-crown", "couleur": "#fbbf24",
            "niveau": "avance",
            "salaire": "1 000 000 – 3 000 000 FCFA/mois",
            "secteurs": "Grandes entreprises, institutions publiques",
            "description": "Pilote la stratégie RH globale : politique de rémunération, développement des talents, culture d'entreprise, relations sociales.",
            "competences": ["Stratégie RH", "Leadership", "Tableau de bord RH", "Droit social", "Négociation collective", "SIRH"]
        },
        {
            "slug": "hrbp", "titre": "HRBP — HR Business Partner",
            "categorie": "Direction & Stratégie", "icone": "fas fa-handshake", "couleur": "#34d399",
            "niveau": "intermediaire",
            "salaire": "500 000 – 1 300 000 FCFA/mois",
            "secteurs": "Grandes entreprises, multinationales",
            "description": "Sert d'interface entre la DRH et les managers opérationnels. Aligne la stratégie RH sur les objectifs métier, accompagne le changement.",
            "competences": ["Stratégie RH", "OKR", "Change Management", "Coaching managers", "Analytics RH", "Agilité RH"]
        },
        {
            "slug": "chef-projet-sirh", "titre": "Chef de Projet SIRH",
            "categorie": "Administration RH", "icone": "fas fa-laptop-code", "couleur": "#60a5fa",
            "niveau": "intermediaire",
            "salaire": "500 000 – 1 100 000 FCFA/mois",
            "secteurs": "Grandes entreprises, cabinets de conseil IT",
            "description": "Pilote le déploiement et l'administration des logiciels RH. SAP HCM, Workday, Oracle HCM. Rôle hybride tech + RH en forte croissance.",
            "competences": ["SAP HCM", "Workday", "Oracle HCM", "Gestion projet", "AMOA", "Tests", "Formation utilisateurs"]
        },
        {
            "slug": "people-analytics", "titre": "People Analytics",
            "categorie": "Direction & Stratégie", "icone": "fas fa-chart-pie", "couleur": "#22d3ee",
            "niveau": "avance",
            "salaire": "550 000 – 1 500 000 FCFA/mois",
            "secteurs": "Grandes entreprises, scale-ups tech",
            "description": "Utilise la data pour prendre de meilleures décisions RH : prédire les départs, optimiser le recrutement, analyser l'engagement.",
            "competences": ["Power BI", "Python", "SQL", "Excel avancé", "KPIs RH", "Machine Learning RH", "Storytelling data"]
        },
        {
            "slug": "coach-consultant-rh", "titre": "Coach / Consultant RH",
            "categorie": "Formation & Développement", "icone": "fas fa-brain", "couleur": "#a3e635",
            "niveau": "intermediaire",
            "salaire": "400 000 – 1 500 000 FCFA/mois",
            "secteurs": "Cabinets de conseil, activité indépendante",
            "description": "Accompagne les dirigeants, managers et équipes dans leur développement professionnel. Le coaching en entreprise est un marché en forte croissance.",
            "competences": ["Coaching certifié", "Leadership", "Intelligence émotionnelle", "Communication", "Soft Skills", "Facilitation"]
        },
        {
            "slug": "chasseur-de-tetes", "titre": "Chasseur de Têtes",
            "categorie": "Recrutement", "icone": "fas fa-search-plus", "couleur": "#f9a8d4",
            "niveau": "avance",
            "salaire": "700 000 – 3 000 000+ FCFA/mois",
            "secteurs": "Cabinets exec search, activité indépendante",
            "description": "Recrute des profils de haut niveau et des cadres dirigeants pour des entreprises clientes. Rémunération souvent variable avec commissions importantes.",
            "competences": ["Executive Search", "LinkedIn Premium", "Réseau", "Négociation", "Assessment", "Approche directe"]
        },
    ]
}


def seed():
    db = SessionLocal()

    print("Suppression des anciennes données…")
    db.query(models.Competence).delete()
    db.query(models.Vue).delete()
    db.query(models.Metier).delete()
    db.query(models.Filiere).delete()
    db.commit()

    print("Insertion des filières…")
    for data in FILIERES:
        f = models.Filiere(**data)
        db.add(f)
    db.commit()

    print("Insertion des métiers et compétences…")
    for sigle, liste in METIERS.items():
        filiere = db.query(models.Filiere).filter(models.Filiere.sigle == sigle).first()
        if not filiere:
            print(f"  Filière {sigle} introuvable, ignorée.")
            continue
        for m_data in liste:
            competences = m_data.pop("competences", [])
            metier = models.Metier(**m_data, filiere_id=filiere.id)
            db.add(metier)
            db.flush()
            for nom in competences:
                db.add(models.Competence(nom=nom, metier_id=metier.id))
        print(f"  {sigle} : {len(liste)} métiers insérés.")

    db.commit()
    db.close()
    print("\nBase de données remplie avec succès !")


if __name__ == "__main__":
    seed()
