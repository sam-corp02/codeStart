/**
 * app.js
 * Point d'entrée de l'application CodeStart.
 * Contient le router SPA, les appels API et les utilitaires globaux.
 *
 * Tous les modules (Modal, Search, Metiers, ThreeBG) sont exposés
 * dans l'espace global App pour que le HTML inline puisse les appeler.
 */

var App = (function () {

    /* ── URL de l'API backend ──────────────────────────── */
    var API_URL = 'http://localhost:8000';

    /* ── Etat courant de l'application ────────────────── */
    var _state = {
        currentPage:    'accueil',
        currentFiliere: null
    };

    /* ──────────────────────────────────────────────────────
       UTILITAIRES
    ────────────────────────────────────────────────────── */

    /**
     * Affiche une notification toast temporaire.
     * @param {string} message
     * @param {'ok'|'error'} type
     */
    function toast(message, type) {
        var container = document.getElementById('toast-container');
        if (!container) return;

        var el = document.createElement('div');
        el.className = 'toast toast-' + (type || 'ok');
        el.innerHTML = '<i class="fas fa-' + (type === 'error' ? 'exclamation-circle' : 'check-circle') + '"></i>'
            + '<span>' + message + '</span>';

        container.appendChild(el);

        setTimeout(function () {
            el.style.animation = 'toast-out 0.3s ease forwards';
            setTimeout(function () {
                if (el.parentNode) el.parentNode.removeChild(el);
            }, 320);
        }, 3500);
    }

    /* ──────────────────────────────────────────────────────
       COUCHE API
    ────────────────────────────────────────────────────── */

    var API = {

        /**
         * Récupère toutes les filières actives.
         * @param {function} callback - fn(filieres)
         */
        getFilieres: function (callback) {
            fetch(API_URL + '/filieres/')
                .then(function (r) {
                    if (!r.ok) throw new Error('Erreur réseau');
                    return r.json();
                })
                .then(callback)
                .catch(function (err) {
                    console.error('API /filieres/ :', err);
                    toast('Impossible de charger les filières. Vérifiez que l\'API est démarrée.', 'error');
                });
        },

        /**
         * Récupère le détail d'une filière (avec ses métiers).
         * @param {string}   sigle
         * @param {function} callback - fn(filiere)
         */
        getFiliere: function (sigle, callback) {
            fetch(API_URL + '/filieres/' + sigle)
                .then(function (r) {
                    if (!r.ok) throw new Error('Filière introuvable');
                    return r.json();
                })
                .then(callback)
                .catch(function (err) {
                    console.error('API /filieres/' + sigle + ' :', err);
                    toast('Impossible de charger la filière ' + sigle + '.', 'error');
                });
        },

        /**
         * Récupère les statistiques globales.
         * @param {function} callback - fn(stats)
         */
        getStats: function (callback) {
            fetch(API_URL + '/stats/')
                .then(function (r) { return r.json(); })
                .then(callback)
                .catch(function (err) {
                    console.error('API /stats/ :', err);
                });
        }
    };

    /* ──────────────────────────────────────────────────────
       ROUTER SPA
    ────────────────────────────────────────────────────── */

    var Router = {

        /**
         * Revient à la page d'accueil.
         */
        goHome: function () {
            _state.currentPage    = 'accueil';
            _state.currentFiliere = null;

            var pageFiliere  = document.getElementById('page-filiere');
            var pageAccueil  = document.getElementById('page-accueil');

            if (pageFiliere) pageFiliere.classList.remove('active');
            if (pageAccueil) pageAccueil.classList.add('active');

            window.scrollTo({ top: 0 });
            document.title = 'CodeStart — Lance ta carrière tech';
        },

        /**
         * Navigue vers une page filière.
         * @param {string}        sigle    - 'GLAR', 'RT' ou 'RH'
         * @param {function|null} callback - appelé après l'affichage
         */
        goFiliere: function (sigle, callback) {
            _state.currentPage    = 'filiere';
            _state.currentFiliere = sigle;

            var pageAccueil = document.getElementById('page-accueil');
            var pageFiliere = document.getElementById('page-filiere');

            if (pageAccueil) pageAccueil.classList.remove('active');
            if (pageFiliere) pageFiliere.classList.add('active');

            window.scrollTo({ top: 0 });

            var badge = document.getElementById('nav-filiere-badge');
            if (badge) {
                badge.textContent = sigle;
                badge.style.setProperty('--ac', _couleurFiliere(sigle));
            }

            var heroEl = document.getElementById('filiere-hero');
            if (heroEl) {
                heroEl.innerHTML = '<div class="fh-loading"><div class="spinner"></div></div>';
            }

            var gridEl = document.getElementById('metiers-grid-zone');
            if (gridEl) {
                gridEl.innerHTML = '<div class="loading-cards"><div class="spinner"></div></div>';
            }

            var searchInput = document.getElementById('input-search-filiere');
            if (searchInput) searchInput.value = '';

            API.getFiliere(sigle, function (filiere) {
                document.title = 'CodeStart — ' + filiere.sigle;

                Metiers.renderHeroClean(filiere);

                var canvas = document.getElementById('canvas-filiere');
                if (canvas) ThreeBG.initFiliere(canvas, filiere.couleur);

                var sfFiliere = document.getElementById('sf-filiere');
                if (sfFiliere) sfFiliere.style.setProperty('--ac', filiere.couleur);

                var filterBar = document.getElementById('filters-bar');
                if (filterBar) filterBar.style.setProperty('--ac', filiere.couleur);

                var cats = [];
                var seen = {};
                (filiere.metiers || []).forEach(function (m) {
                    if (!seen[m.categorie]) {
                        seen[m.categorie] = true;
                        cats.push(m.categorie);
                    }
                });

                Metiers.renderFilters(cats, filiere.couleur);
                Metiers.renderGrid(filiere.metiers || []);

                if (typeof callback === 'function') callback();
            });
        }
    };

    function _couleurFiliere(sigle) {
        var colors = { GLAR: '#00f5d4', RT: '#ff6b35', RH: '#c77dff' };
        return colors[sigle] || '#00f5d4';
    }

    /* ──────────────────────────────────────────────────────
       INITIALISATION
    ────────────────────────────────────────────────────── */

    function _init() {
        ThreeBG.initAccueil();
        Modal.init();
        Search.init();

        var navHome = document.getElementById('nav-home');
        window.addEventListener('scroll', function () {
            if (navHome) navHome.classList.toggle('scrolled', window.scrollY > 40);
        });

        API.getFilieres(function (filieres) {
            Metiers.renderFilieres(filieres);
        });

        API.getStats(function (stats) {
            var elMetiers  = document.getElementById('stat-metiers');
            var elFilieres = document.getElementById('stat-filieres');

            if (elMetiers)  elMetiers.textContent  = stats.nb_metiers  + ' métiers';
            if (elFilieres) elFilieres.textContent = stats.nb_filieres + ' filières';

            Metiers.renderTopMetiers(stats.top_metiers || []);
        });
    }

    document.addEventListener('DOMContentLoaded', _init);

    /* ── Espace public accessible depuis le HTML ────────── */
    return {
        API_URL: API_URL,
        Router:  Router,
        Modal:   Modal,
        Search:  Search,
        Metiers: Metiers,
        toast:   toast
    };

}());
