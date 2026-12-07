(function () {
  "use strict";
  // Palette taken from the Medlock logo
  var C = {
    land: "#f6f7f8", water: "#bfe9f7", park: "#e6efe9", road: "#ffffff", roadCase: "#dfe2e6",
    major: "#ffffff", majorCase: "#c9cdd2", building: "#eceef0", label: "#5d5e63",
    route: "#006e8f", cyan: "#09b1e0", ink: "#2f3033"
  };
  var el = document.getElementById("map"), dataEl = document.getElementById("map-data");
  if (!el || !dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var me = document.currentScript && document.currentScript.src;
  var base = me ? me.replace(/assets\/map\.js.*$/, "") : "";
  var cards = Array.prototype.slice.call(document.querySelectorAll(".office"));
  var map = null, current = "manchester", touched = false;

  function boundsFor(office) {
    var b = [[Infinity, Infinity], [-Infinity, -Infinity]];
    function add(c) { b[0][0] = Math.min(b[0][0], c[0]); b[0][1] = Math.min(b[0][1], c[1]); b[1][0] = Math.max(b[1][0], c[0]); b[1][1] = Math.max(b[1][1], c[1]); }
    add([D.offices[office].lng, D.offices[office].lat]);
    Object.keys(D.routes).forEach(function (k) { if (D.routes[k].office === office) D.routes[k].coords.forEach(add); });
    return b;
  }
  function pad() { return window.innerWidth < 640 ? { top: 50, bottom: 40, left: 30, right: 30 } : { top: 70, bottom: 60, left: 70, right: 70 }; }
  function show(office, animate) {
    current = office;
    cards.forEach(function (c) { c.setAttribute("aria-pressed", c.dataset.office === office ? "true" : "false"); });
    if (map) map.fitBounds(boundsFor(office), { padding: pad(), duration: animate ? 900 : 0, maxZoom: 16.2 });
  }
  cards.forEach(function (c) { c.addEventListener("click", function () { touched = false; show(c.dataset.office, true); }); });

  function recolour() {
    map.getStyle().layers.forEach(function (l) {
      var id = l.id, t = l.type;
      try {
        if (t === "background") map.setPaintProperty(id, "background-color", C.land);
        else if (t === "fill" && /water/.test(id)) map.setPaintProperty(id, "fill-color", C.water);
        else if (t === "line" && /waterway|river/.test(id)) map.setPaintProperty(id, "line-color", C.water);
        else if (t === "fill" && /park|landuse|landcover|wood|grass/.test(id)) map.setPaintProperty(id, "fill-color", C.park);
        else if (t === "fill" && /building/.test(id)) map.setPaintProperty(id, "fill-color", C.building);
        else if (t === "symbol" && l.layout && l.layout["text-field"]) {
          map.setPaintProperty(id, "text-color", C.label);
          if (/poi/.test(id)) map.setLayoutProperty(id, "visibility", "none");
        }
      } catch (e) {}
    });
  }

  function marker(html, cls, lngLat, offset, anchor) {
    var d = document.createElement("div");
    d.className = cls; d.innerHTML = html;
    return new maplibregl.Marker({ element: d, offset: offset || [0, 0], anchor: anchor || "center" }).setLngLat(lngLat).addTo(map);
  }

  function build() {
    map = new maplibregl.Map({
      container: el.appendChild(Object.assign(document.createElement("div"), { className: "mapgl" })),
      style: "https://tiles.openfreemap.org/styles/positron",
      bounds: boundsFor(current), fitBoundsOptions: { padding: pad() },
      attributionControl: { compact: true }, cooperativeGestures: false, dragRotate: false, pitchWithRotate: false
    });
    if (window.innerWidth >= 640) map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "top-right");
    ["dragstart", "zoomstart"].forEach(function (ev) { map.on(ev, function (e) { if (e.originalEvent) touched = true; }); });
    map.on("load", function () {
      recolour();
      var feats = Object.keys(D.routes).map(function (k) {
        return { type: "Feature", properties: { k: k }, geometry: { type: "LineString", coordinates: D.routes[k].coords } };
      });
      map.addSource("routes", { type: "geojson", data: { type: "FeatureCollection", features: feats } });
      map.addLayer({ id: "routes-case", type: "line", source: "routes", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-color": "#fff", "line-width": 9 } });
      map.addLayer({ id: "routes", type: "line", source: "routes", layout: { "line-cap": "round", "line-join": "round" }, paint: { "line-color": C.route, "line-width": 4.5, "line-dasharray": [1.2, 1.4] } });
      var mark = document.querySelector(".ftr__brand .mark");
      Object.keys(D.offices).forEach(function (k) {
        var o = D.offices[k];
        marker((mark ? mark.outerHTML : "") + '<span class="sr">' + o.label + "</span>", "pin", [o.lng, o.lat]);
      });
      Object.keys(D.routes).forEach(function (k) {
        var r = D.routes[k], c = r.coords[0];
        marker(r.label + "<b>" + r.min + " " + D.min + "</b>", "stn", c, [0, -4], "bottom");
      });
      el.querySelector(".map__fallback").style.display = "none";
    });
    var rt;
    window.addEventListener("resize", function () {
      clearTimeout(rt);
      rt = setTimeout(function () { if (!touched) show(current, false); }, 150);
    });
  }

  function load() {
    if (window.maplibregl) return build();
    var css = document.createElement("link");
    css.rel = "stylesheet"; css.href = base + "assets/vendor/maplibre/maplibre-gl.css";
    document.head.appendChild(css);
    var s = document.createElement("script");
    s.src = base + "assets/vendor/maplibre/maplibre-gl.js";
    s.onload = build;
    document.head.appendChild(s);
  }

  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); load(); }
    }, { rootMargin: "400px" });
    io.observe(el);
  } else load();
})();
