/**
 * metiers.js
 * Construit et insère dans le DOM les cartes de métiers
 * et le hero d'une page filière à partir des données API.
 */

var Metiers = (function () {

    /**
     * Retourne le HTML d'une carte métier.
     * @param {object} metier - objet MetierResume (avec competences)
     */
    function _buildCard(metier) {
        var color  = metier.couleur || '#00f5d4';
        var niveau = metier.niveau  || 'intermediaire';

        var labelNiveau = {
            debutant:      'Débutant OK',
            intermediaire: 'Intermédiaire',
            avance:        'Avancé'
        }[niveau] || niveau;

        /* On prend les 4 premières compétences pour les tags de la carte */
        var competences = metier.competences || [];
        var tags = competences.slice(0, 4).map(function (c) {
            return '<span>' + c.nom + '</span>';
        }).join('');

        /* On stocke toutes les compétences dans data-tags pour la recherche */
        var allTagsText = competences.map(function (c) {
            return c.nom;
        }).join(' ');

        /* Extrait les 110 premiers caractères de la description */
        var descCourte = (metier.description || '').substring(0, 110);
        if (metier.description && metier.description.length > 110) {
            descCourte += '…';
        }

        return '<div class="mc"'
            + ' data-cat="'   + (metier.categorie || '').toLowerCase() + '"'
            + ' data-titre="' + (metier.titre     || '').toLowerCase() + '"'
            + ' data-tags="'  + allTagsText.toLowerCase()              + '"'
            + ' onclick="App.Modal.open(\'' + metier.slug + '\')">'

            + '<div class="mc-stripe" style="background:' + color + '"></div>'

            + '<div class="mc-header">'
            + '<div class="mc-ico" style="--c:' + color + '"><i class="' + metier.icone + '"></i></div>'
            + '<span class="mc-cat">' + metier.categorie + '</span>'
            + '</div>'

            + '<h3>' + metier.titre + '</h3>'
            + '<p>' + descCourte + '</p>'

            + '<div class="mc-tags">' + tags + '</div>'

            + '<div class="mc-foot">'
            + '<span class="lvl lvl-' + niveau + '">' + labelNiveau + '</span>'
            + '<span class="mc-arrow"><i class="fas fa-arrow-right"></i></span>'
            + '</div>'

            + '</div>';
    }

    /**
     * Insère les boutons de filtre dans la barre.
     * @param {string[]} categories
     * @param {string}   accentColor
     */
    function renderFilters(categories, accentColor) {
        var bar = document.getElementById('filters-bar');
        if (!bar) return;

        var html = '<button class="filter-btn active" data-filter="tous"'
            + ' onclick="App.Search.setFilter(this)">Tous</button>';

        categories.forEach(function (cat) {
            html += '<button class="filter-btn"'
                + ' data-filter="' + cat.toLowerCase() + '"'
                + ' onclick="App.Search.setFilter(this)">'
                + cat
                + '</button>';
        });

        bar.innerHTML = html;
        bar.style.setProperty('--ac', accentColor);
    }

    /**
     * Insère les cartes métiers dans la grille et active l'observer d'animation.
     * @param {Array} metiers - liste de MetierResume
     */
    function renderGrid(metiers) {
        var grid = document.getElementById('metiers-grid-zone');
        if (!grid) return;

        if (!metiers || metiers.length === 0) {
            grid.innerHTML = '<div class="loading-cards">'
                + '<span style="font-family:var(--font-mono);color:var(--text-3)">Aucun métier disponible.</span>'
                + '</div>';
            return;
        }

        grid.innerHTML = metiers.map(_buildCard).join('');

        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                var card = entry.target;
                var idx  = Array.from(card.parentNode.children).indexOf(card);
                card.style.animationDelay = (idx % 8 * 0.055) + 's';
                card.style.animation = 'none';
                void card.offsetWidth;
                card.style.animation = 'card-in 0.42s ease both';
                observer.unobserve(card);
            });
        }, { threshold: 0.08 });

        grid.querySelectorAll('.mc').forEach(function (card) {
            observer.observe(card);
        });
    }

    /**
     * Construit et insère le hero d'une page filière.
     * @param {object} filiere - objet FiliereDetail
     */
    function renderHeroClean(filiere) {
        var hero = document.getElementById('filiere-hero');
        if (!hero) return;

        var color = filiere.couleur || '#00f5d4';
        var nb    = (filiere.metiers || []).length;

        /* Sépare "Partie 1 & Partie 2" pour mettre l'accent sur la 2e partie */
        var parts = (filiere.nom || '').split(' & ');
        var titreHtml;
        if (parts.length === 2) {
            titreHtml = parts[0] + ' &amp;<br/>'
                + '<span class="fh-accent" style="color:' + color + '">'
                + parts[1]
                + '</span>';
        } else {
            titreHtml = '<span class="fh-accent" style="color:' + color + '">'
                + filiere.nom
                + '</span>';
        }

        hero.style.setProperty('--ac', color);

        hero.innerHTML = ''
            + '<div class="fh-badge" style="'
            + 'color:' + color + ';'
            + 'border-color:color-mix(in srgb,' + color + ' 30%,transparent)">'
            + '<i class="' + filiere.icone + '"></i>&nbsp; Option 0' + filiere.numero
            + '</div>'

            + '<h1 class="fh-title">' + titreHtml + '</h1>'

            + '<div class="fh-desc"><p>' + filiere.description + '</p></div>'

            + '<div class="fh-stats">'
            + '<div class="fh-stat">'
            + '<span class="fh-stat-n">' + nb + '+</span>'
            + '<span class="fh-stat-l">Métiers</span>'
            + '</div>'
            + '<div class="fh-stat">'
            + '<span class="fh-stat-n">100%</span>'
            + '<span class="fh-stat-l">Employabilité</span>'
            + '</div>'
            + '<div class="fh-stat">'
            + '<span class="fh-stat-n">↑↑</span>'
            + '<span class="fh-stat-l">Demande</span>'
            + '</div>'
            + '</div>';
    }

    /**
     * Construit les cartes "Top métiers consultés" sur l'accueil.
     * @param {Array} topMetiers
     */
    function renderTopMetiers(topMetiers) {
        var grid = document.getElementById('top-grid');
        if (!grid) return;

        if (!topMetiers || topMetiers.length === 0) {
            grid.innerHTML = '<p style="font-family:var(--font-mono);color:var(--text-3);'
                + 'font-size:.8rem;padding:20px">Aucune consultation pour l\'instant.</p>';
            return;
        }

        var html = topMetiers.map(function (m) {
            var color = m.couleur || '#00f5d4';
            return '<div class="top-card" onclick="App.Modal.open(\'' + m.slug + '\')">'
                + '<div class="top-card-ico" style="'
                + 'background:color-mix(in srgb,' + color + ' 14%,transparent);'
                + 'border:1px solid color-mix(in srgb,' + color + ' 26%,transparent);'
                + 'color:' + color + '">'
                + '<i class="' + m.icone + '"></i>'
                + '</div>'
                + '<div class="top-card-info">'
                + '<div class="top-card-title">' + m.titre + '</div>'
                + '<div class="top-card-meta">' + m.categorie + '</div>'
                + '</div>'
                + '<div class="top-card-vues">'
                + '<i class="fas fa-eye" style="margin-right:4px"></i>'
                + (m.nb_vues || 0)
                + '</div>'
                + '</div>';
        }).join('');

        grid.innerHTML = html;
    }

    /**
     * Construit les cartes filières sur la page d'accueil.
     * @param {Array} filieres - liste de FiliereResume
     */
    function renderFilieres(filieres) {
        var grid = document.getElementById('filieres-grid');
        if (!grid) return;

        var shortDescs = {
            GLAR: 'Développement logiciel, architecture et gestion des infrastructures réseau.',
            RT:   'Conception et déploiement des réseaux filaires, sans-fil et télécommunications.',
            RH:   'Gestion du capital humain, recrutement, formation et stratégie RH digitale.'
        };

        var pillsMap = {
            GLAR: ['Dev Web', 'Réseau', 'IA', 'Cloud'],
            RT:   ['5G', 'VoIP', 'Fibres', 'IoT'],
            RH:   ['Recrutement', 'SIRH', 'Formation', 'Droit social']
        };

        var html = filieres.map(function (f) {
            var pills = (pillsMap[f.sigle] || []).map(function (p) {
                return '<span>' + p + '</span>';
            }).join('');

            return '<div class="filiere-card" style="--ac:' + f.couleur + '"'
                + ' onclick="App.Router.goFiliere(\'' + f.sigle + '\')">'
                + '<div class="fc-glow"></div>'
                + '<div class="fc-corner tl"></div>'
                + '<div class="fc-corner tr"></div>'
                + '<div class="fc-corner bl"></div>'
                + '<div class="fc-corner br"></div>'
                + '<div class="fc-number">0' + f.numero + '</div>'
                + '<div class="fc-icon"><i class="' + f.icone + '"></i></div>'
                + '<div>'
                + '<span class="fc-sigle">' + f.sigle + '</span><br/>'
                + '<span class="fc-nom">' + f.nom + '</span>'
                + '</div>'
                + '<p class="fc-desc">' + (shortDescs[f.sigle] || '') + '</p>'
                + '<div class="fc-pills">'
                + pills
                + '<span>+' + f.nb_metiers + ' métiers</span>'
                + '</div>'
                + '<button class="fc-btn">Entrer &nbsp;<i class="fas fa-arrow-right"></i></button>'
                + '</div>';
        }).join('');

        /* Carte "Bientôt" */
        html += '<div class="filiere-card fc-disabled">'
            + '<div class="fc-soon-badge">Bientôt</div>'
            + '<div class="fc-number">04</div>'
            + '<div class="fc-icon" style="color:var(--text-3)"><i class="fas fa-flask"></i></div>'
            + '<div>'
            + '<span class="fc-sigle" style="color:var(--text-3)">CYBER</span><br/>'
            + '<span class="fc-nom" style="color:var(--text-3)">Cybersécurité &amp; Forensics</span>'
            + '</div>'
            + '<p class="fc-desc" style="color:var(--text-3)">Sécurité offensive et défensive, investigation numérique.</p>'
            + '<div class="fc-pills"></div>'
            + '<button class="fc-btn" style="color:var(--text-3)" disabled>Disponible prochainement</button>'
            + '</div>';

        grid.innerHTML = html;
    }

    return {
        renderFilieres:   renderFilieres,
        renderHeroClean:  renderHeroClean,
        renderFilters:    renderFilters,
        renderGrid:       renderGrid,
        renderTopMetiers: renderTopMetiers
    };

}());
