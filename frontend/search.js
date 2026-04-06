/**
 * search.js
 * Gestion de la barre de recherche globale (accueil) et
 * de la recherche/filtrage dans une page filière.
 */

var Search = (function () {

    var _debounceTimer = null;

    function _debounce(fn, delay) {
        clearTimeout(_debounceTimer);
        _debounceTimer = setTimeout(fn, delay);
    }

    /**
     * Affiche le dropdown de résultats de recherche globale.
     * @param {Array} items  - tableau de MetierResume venant de l'API
     * @param {string} query - texte de la recherche
     */
    function _renderDropdown(items, query) {
        var dropdown = document.getElementById('dropdown-home');
        if (!dropdown) return;

        if (items.length === 0) {
            dropdown.innerHTML = '<div class="sd-empty"><i class="fas fa-search" style="margin-right:8px;opacity:.4"></i>Aucun résultat pour "' + query + '"</div>';
            dropdown.classList.add('open');
            return;
        }

        var colors = { GLAR: '#00f5d4', RT: '#ff6b35', RH: '#c77dff' };
        var html   = '';

        items.slice(0, 8).forEach(function (m) {
            var filiere = (m.categorie || '').split('·')[1]
                ? (m.categorie || '').split('·')[1].trim()
                : '';
            var filColor = colors[filiere] || '#888';
            var pageId   = { GLAR: 'GLAR', RT: 'RT', RH: 'RH' }[filiere] || '';

            html += '<div class="sd-item" onclick="App.Search._onDropdownClick(\'' + m.slug + '\',\'' + pageId + '\')">';
            html += '<div class="sd-ico" style="'
                + 'background:color-mix(in srgb,' + m.couleur + ' 14%,transparent);'
                + 'border:1px solid color-mix(in srgb,' + m.couleur + ' 26%,transparent);'
                + 'color:' + m.couleur + '">'
                + '<i class="' + m.icone + '"></i></div>';
            html += '<div class="sd-info">'
                + '<div class="sd-title">' + m.titre + '</div>'
                + '<div class="sd-sub">' + m.categorie + '</div>'
                + '</div>';
            if (filiere) {
                html += '<span class="sd-badge" style="'
                    + 'background:color-mix(in srgb,' + filColor + ' 12%,transparent);'
                    + 'border:1px solid color-mix(in srgb,' + filColor + ' 26%,transparent);'
                    + 'color:' + filColor + '">' + filiere + '</span>';
            }
            html += '</div>';
        });

        dropdown.innerHTML = html;
        dropdown.classList.add('open');
    }

    /**
     * Lance la recherche globale depuis l'accueil.
     * @param {string} q - texte saisi
     */
    function searchHome(q) {
        var dropdown = document.getElementById('dropdown-home');
        if (!dropdown) return;

        if (!q || q.trim().length < 2) {
            dropdown.classList.remove('open');
            return;
        }

        _debounce(function () {
            fetch(App.API_URL + '/metiers/?q=' + encodeURIComponent(q.trim()))
                .then(function (r) { return r.json(); })
                .then(function (data) { _renderDropdown(data, q); })
                .catch(function () { dropdown.classList.remove('open'); });
        }, 280);
    }

    /**
     * Appelé quand on clique sur un résultat du dropdown.
     */
    function _onDropdownClick(slug, filiereSigle) {
        var dropdown = document.getElementById('dropdown-home');
        var input    = document.getElementById('input-search-home');
        if (dropdown) dropdown.classList.remove('open');
        if (input)    input.value = '';

        if (filiereSigle) {
            App.Router.goFiliere(filiereSigle, function () {
                setTimeout(function () { App.Modal.open(slug); }, 500);
            });
        } else {
            App.Modal.open(slug);
        }
    }

    function clearHome() {
        var input    = document.getElementById('input-search-home');
        var dropdown = document.getElementById('dropdown-home');
        if (input)    input.value = '';
        if (dropdown) dropdown.classList.remove('open');
    }

    /**
     * Filtre les cartes métiers visibles selon le texte saisi et le filtre actif.
     * Appelé en temps réel (oninput).
     */
    function filterCards() {
        var input  = document.getElementById('input-search-filiere');
        var query  = input ? input.value.toLowerCase().trim() : '';
        var grid   = document.getElementById('metiers-grid-zone');
        var noRes  = document.getElementById('no-results');
        if (!grid) return;

        var activeBtn  = document.querySelector('.filter-btn.active');
        var activeFilter = activeBtn ? activeBtn.dataset.filter : 'tous';

        var cards   = grid.querySelectorAll('.mc');
        var visible = 0;

        cards.forEach(function (card, idx) {
            var cat   = (card.dataset.cat   || '').toLowerCase();
            var titre = (card.dataset.titre || '').toLowerCase();
            var tags  = (card.dataset.tags  || '').toLowerCase();

            var matchFilter = (activeFilter === 'tous' || cat === activeFilter);
            var matchSearch = (
                query === '' ||
                titre.indexOf(query) !== -1 ||
                tags.indexOf(query)  !== -1 ||
                cat.indexOf(query)   !== -1
            );

            if (matchFilter && matchSearch) {
                card.classList.remove('mc-hidden');
                card.style.animationDelay = (Math.floor(visible / 1) % 8 * 0.055) + 's';
                card.style.animation = 'none';
                void card.offsetWidth;
                card.style.animation = 'card-in 0.38s ease both';
                visible++;
            } else {
                card.classList.add('mc-hidden');
            }
        });

        if (noRes) {
            noRes.classList.toggle('hidden', visible > 0);
        }
    }

    function clearFiliere() {
        var input = document.getElementById('input-search-filiere');
        if (input) input.value = '';
        filterCards();
    }

    /**
     * Sélectionne un filtre et relance le filtrage.
     * @param {HTMLElement} btn
     */
    function setFilter(btn) {
        document.querySelectorAll('.filter-btn').forEach(function (b) {
            b.classList.remove('active');
        });
        btn.classList.add('active');
        filterCards();
    }

    function _closeDropdownOnOutsideClick(e) {
        var sf       = document.getElementById('sf-home');
        var dropdown = document.getElementById('dropdown-home');
        if (!sf || !dropdown) return;
        if (!sf.contains(e.target) && !dropdown.contains(e.target)) {
            dropdown.classList.remove('open');
        }
    }

    function init() {
        var input = document.getElementById('input-search-home');
        if (input) {
            input.addEventListener('input', function () {
                searchHome(this.value);
            });
        }
        document.addEventListener('click', _closeDropdownOnOutsideClick);
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') {
                var dropdown = document.getElementById('dropdown-home');
                if (dropdown) dropdown.classList.remove('open');
            }
        });
    }

    return {
        init:             init,
        searchHome:       searchHome,
        clearHome:        clearHome,
        filterCards:      filterCards,
        clearFiliere:     clearFiliere,
        setFilter:        setFilter,
        _onDropdownClick: _onDropdownClick
    };

}());
