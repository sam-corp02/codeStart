/**
 * three-bg.js
 * Gestion des fonds 3D avec Three.js pour l'accueil et les pages filières.
 */

var ThreeBG = (function () {

    var _accueilRenderer = null;

    function _createRenderer(canvas, alpha) {
        var renderer = new THREE.WebGLRenderer({ canvas: canvas, alpha: alpha, antialias: true });
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
        renderer.setSize(window.innerWidth, window.innerHeight);
        return renderer;
    }

    function _addResizeListener(camera, renderer) {
        window.addEventListener('resize', function () {
            camera.aspect = window.innerWidth / window.innerHeight;
            camera.updateProjectionMatrix();
            renderer.setSize(window.innerWidth, window.innerHeight);
        });
    }

    /**
     * Initialise le fond 3D de la page d'accueil.
     * Particules colorées + anneaux orbitaux + icosaèdre + grille holographique.
     */
    function initAccueil() {
        var canvas = document.getElementById('canvas-accueil');
        if (!canvas || typeof THREE === 'undefined') return;
        if (_accueilRenderer) return;

        var scene    = new THREE.Scene();
        var camera   = new THREE.PerspectiveCamera(60, window.innerWidth / window.innerHeight, 0.1, 1000);
        var renderer = _createRenderer(canvas, true);
        _accueilRenderer = renderer;
        camera.position.z = 80;

        /* -- Particules -- */
        var COUNT  = 1400;
        var pos    = new Float32Array(COUNT * 3);
        var colors = new Float32Array(COUNT * 3);
        var palette = [
            [0.0, 0.96, 0.83],
            [0.78, 0.49, 1.0],
            [1.0, 0.42, 0.20],
            [0.2, 0.5, 1.0]
        ];

        for (var i = 0; i < COUNT; i++) {
            pos[i * 3]     = (Math.random() - 0.5) * 220;
            pos[i * 3 + 1] = (Math.random() - 0.5) * 220;
            pos[i * 3 + 2] = (Math.random() - 0.5) * 160;
            var c = palette[Math.floor(Math.random() * palette.length)];
            colors[i * 3]     = c[0];
            colors[i * 3 + 1] = c[1];
            colors[i * 3 + 2] = c[2];
        }

        var geoP = new THREE.BufferGeometry();
        geoP.setAttribute('position', new THREE.BufferAttribute(pos, 3));
        geoP.setAttribute('color',    new THREE.BufferAttribute(colors, 3));
        var matP = new THREE.PointsMaterial({ size: 0.5, vertexColors: true, transparent: true, opacity: 0.72 });
        var particles = new THREE.Points(geoP, matP);
        scene.add(particles);

        /* -- Grille holographique -- */
        var grid = new THREE.GridHelper(220, 32, 0x003322, 0x001a11);
        grid.position.y = -65;
        grid.rotation.x = Math.PI / 14;
        scene.add(grid);

        /* -- Lignes de connexion -- */
        var lineMat = new THREE.LineBasicMaterial({ color: 0x00f5d4, transparent: true, opacity: 0.07 });
        for (var l = 0; l < 45; l++) {
            var lGeo = new THREE.BufferGeometry();
            var lPos = new Float32Array(6);
            for (var v = 0; v < 2; v++) {
                lPos[v * 3]     = (Math.random() - 0.5) * 200;
                lPos[v * 3 + 1] = (Math.random() - 0.5) * 200;
                lPos[v * 3 + 2] = (Math.random() - 0.5) * 120;
            }
            lGeo.setAttribute('position', new THREE.BufferAttribute(lPos, 3));
            scene.add(new THREE.Line(lGeo, lineMat));
        }

        /* -- Anneaux -- */
        var ring1 = new THREE.Mesh(
            new THREE.TorusGeometry(26, 0.14, 8, 100),
            new THREE.MeshBasicMaterial({ color: 0x00f5d4, transparent: true, opacity: 0.16 })
        );
        scene.add(ring1);

        var ring2 = new THREE.Mesh(
            new THREE.TorusGeometry(38, 0.08, 8, 100),
            new THREE.MeshBasicMaterial({ color: 0xc77dff, transparent: true, opacity: 0.1 })
        );
        ring2.rotation.x = Math.PI / 3;
        scene.add(ring2);

        /* -- Icosaèdre central -- */
        var ico = new THREE.Mesh(
            new THREE.IcosahedronGeometry(9, 0),
            new THREE.MeshBasicMaterial({ color: 0x00f5d4, wireframe: true, transparent: true, opacity: 0.11 })
        );
        scene.add(ico);

        /* -- Interaction souris -- */
        var mx = 0;
        var my = 0;
        document.addEventListener('mousemove', function (e) {
            mx = (e.clientX / window.innerWidth  - 0.5) * 2;
            my = (e.clientY / window.innerHeight - 0.5) * 2;
        });

        _addResizeListener(camera, renderer);

        var t = 0;
        function animate() {
            requestAnimationFrame(animate);
            t += 0.005;
            particles.rotation.y += 0.0006;
            particles.rotation.x += 0.0002;
            ring1.rotation.z     += 0.003;
            ring2.rotation.y     += 0.002;
            ico.rotation.x       += 0.004;
            ico.rotation.y       += 0.006;
            grid.position.z = Math.sin(t * 0.5) * 12;
            camera.position.x += (mx * 8 - camera.position.x) * 0.04;
            camera.position.y += (-my * 8 - camera.position.y) * 0.04;
            camera.lookAt(scene.position);
            renderer.render(scene, camera);
        }
        animate();
    }

    /**
     * Initialise le fond 3D d'une page filière.
     * @param {HTMLCanvasElement} canvas
     * @param {string} colorHex - couleur hexadécimale de la filière
     */
    function initFiliere(canvas, colorHex) {
        if (!canvas || typeof THREE === 'undefined') return;
        if (canvas.dataset.init) return;
        canvas.dataset.init = '1';

        var color    = parseInt(colorHex.replace('#', ''), 16);
        var scene    = new THREE.Scene();
        var camera   = new THREE.PerspectiveCamera(70, window.innerWidth / window.innerHeight, 0.1, 500);
        var renderer = _createRenderer(canvas, true);
        camera.position.z = 60;

        /* -- Particules -- */
        var CNT = 700;
        var p   = new Float32Array(CNT * 3);
        for (var i = 0; i < CNT; i++) {
            p[i * 3]     = (Math.random() - 0.5) * 180;
            p[i * 3 + 1] = (Math.random() - 0.5) * 180;
            p[i * 3 + 2] = (Math.random() - 0.5) * 100;
        }
        var geo = new THREE.BufferGeometry();
        geo.setAttribute('position', new THREE.BufferAttribute(p, 3));
        var mat = new THREE.PointsMaterial({ size: 0.42, color: color, transparent: true, opacity: 0.5 });
        scene.add(new THREE.Points(geo, mat));

        /* -- Anneau décoratif -- */
        var torus = new THREE.Mesh(
            new THREE.TorusGeometry(22, 0.1, 6, 80),
            new THREE.MeshBasicMaterial({ color: color, transparent: true, opacity: 0.13 })
        );
        scene.add(torus);

        _addResizeListener(camera, renderer);

        function anim() {
            requestAnimationFrame(anim);
            torus.rotation.x += 0.003;
            torus.rotation.y += 0.002;
            renderer.render(scene, camera);
        }
        anim();
    }

    return {
        initAccueil: initAccueil,
        initFiliere: initFiliere
    };

}());
