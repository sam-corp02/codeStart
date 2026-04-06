/**
 * modal.js
 * Ouvre, remplit et ferme la modal de détail d'un métier.
 */

var Modal = (function () {

    var _overlay = null;
    var _content = null;
    var _isOpen  = false;

    function _init() {
        _overlay = document.getElementById('modal-overlay');
        _content = document.getElementById('modal-content');

        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape' && _isOpen) {
                close();
            }
        });
    }

    /**
     * Construit le HTML du contenu de la modal à partir des données d'un métier.
     * @param {object} metier - objet retourné par l'API (MetierDetail)
     */
    function _buildHtml(metier) {
        var color  = metier.couleur || '#00f5d4';
        var niveau = metier.niveau  || 'intermediaire';

        var labelNiveau = {
            debutant:      'Accessible aux débutants',
            intermediaire: 'Niveau intermédiaire',
            avance:        'Niveau avancé'
        }[niveau] || niveau;

        var html = '';

        html += '<div class="m-icon-wrap" style="'
            + 'background:color-mix(in srgb,' + color + ' 14%,transparent);'
            + 'border:1px solid color-mix(in srgb,' + color + ' 28%,transparent);'
            + 'color:' + color + '">'
            + '<i class="' + metier.icone + '"></i>'
            + '</div>';

        html += '<div class="m-title">' + metier.titre + '</div>';
        html += '<div class="m-cat">// ' + metier.categorie.toUpperCase() + '</div>';

        html += '<div class="m-section">// DESCRIPTION</div>';
        html += '<p class="m-desc">' + metier.description + '</p>';

        if (metier.competences && metier.competences.length > 0) {
            html += '<div class="m-section">// COMPÉTENCES CLÉS</div>';
            html += '<div class="m-skills">';
            metier.competences.forEach(function (c) {
                html += '<span class="m-skill" style="'
                    + 'background:color-mix(in srgb,' + color + ' 8%,transparent);'
                    + 'border:1px solid color-mix(in srgb,' + color + ' 22%,transparent);'
                    + 'color:' + color + '">' + c.nom + '</span>';
            });
            html += '</div>';
        }

        if (metier.salaire) {
            html += '<div class="m-section">// SALAIRE ESTIMÉ (AFRIQUE)</div>';
            html += '<p class="m-salary">' + metier.salaire + '</p>';
        }

        if (metier.secteurs) {
            html += '<div class="m-section">// OÙ TRAVAILLER</div>';
            html += '<p class="m-secteurs">' + metier.secteurs + '</p>';
        }

        html += '<div class="m-section">// NIVEAU</div>';
        html += '<span class="lvl lvl-' + niveau + '">' + labelNiveau + '</span>';

        if (metier.nb_vues > 0) {
            html += '<p class="m-vues"><i class="fas fa-eye" style="margin-right:6px"></i>'
                + metier.nb_vues + ' consultation' + (metier.nb_vues > 1 ? 's' : '') + '</p>';
        }

        html += '<div class="m-cta">'
            + '<i class="fas fa-road"></i>&nbsp; '
            + 'Parcours d\'apprentissage — <strong style="color:var(--c-glar)">Bientôt sur CodeStart</strong>'
            + '</div>';

        return html;
    }

    /**
     * Ouvre la modal pour un métier identifié par son slug.
     * Appelle l'API pour récupérer les détails.
     * @param {string} slug
     */
    function open(slug) {
        if (!_overlay || !_content) return;

        _content.innerHTML = '<div class="loading-cards"><div class="spinner"></div></div>';
        _overlay.classList.add('open');
        document.body.style.overflow = 'hidden';
        _isOpen = true;

        fetch(App.API_URL + '/metiers/' + slug)
            .then(function (resp) {
                if (!resp.ok) throw new Error('Métier introuvable');
                return resp.json();
            })
            .then(function (metier) {
                _content.innerHTML = _buildHtml(metier);
            })
            .catch(function () {
                _content.innerHTML = '<p style="color:var(--red);font-family:var(--font-mono);padding:20px">Erreur lors du chargement du métier.</p>';
            });
    }

    function close() {
        if (!_overlay) return;
        _overlay.classList.remove('open');
        document.body.style.overflow = '';
        _isOpen = false;
    }

    return {
        init:  _init,
        open:  open,
        close: close
    };

}());
