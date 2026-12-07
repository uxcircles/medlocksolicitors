(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* menu */
  var burger = $(".burger"), nav = $("#nav");
  if (burger && nav) {
    var setMenu = function (open) {
      burger.setAttribute("aria-expanded", open ? "true" : "false");
      nav.classList.toggle("open", open);
      document.body.classList.toggle("menu-open", open);
    };
    burger.addEventListener("click", function () { setMenu(burger.getAttribute("aria-expanded") !== "true"); });
    $$("a", nav).forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") setMenu(false); });
  }

  /* calculators */
  var T = {};
  try { T = JSON.parse($("#i18n").textContent); } catch (e) {}
  var gbp = function (n) { return "£" + Math.round(n).toLocaleString("en-GB"); };

  var tabs = $$(".tool__tabs [role=tab]");
  function selectTab(btn) {
    tabs.forEach(function (b) {
      var on = b === btn;
      b.setAttribute("aria-selected", on ? "true" : "false");
      b.tabIndex = on ? 0 : -1;
      document.getElementById(b.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach(function (b, i) {
    b.addEventListener("click", function () { selectTab(b); });
    b.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        var n = tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length];
        selectTab(n); n.focus(); e.preventDefault();
      }
    });
  });

  // Medlock Solicitors' published conveyancing bands (fees page, revised 8 Oct 2026)
  var RES = [[100000, 750], [200000, 1000], [300000, 1250], [400000, 1500], [500000, 1750], [750000, 2100]];
  var COM = [[300000, 1500], [500000, 1800]];
  function bandFee(bands, p) {
    for (var i = 0; i < bands.length; i++) if (p <= bands[i][0]) return { fee: bands[i][1], pct: false };
    return { fee: p * 0.005, pct: true };
  }
  function slices(p, bands) { // bands: [[upTo, rate], ...] last upTo = Infinity
    var tax = 0, lo = 0;
    for (var i = 0; i < bands.length; i++) {
      var hi = bands[i][0];
      if (p > lo) tax += (Math.min(p, hi) - lo) * bands[i][1];
      lo = hi;
    }
    return tax;
  }
  // SDLT, England & NI, from 1 April 2025 (GOV.UK). Estimate only.
  var STD = [[125000, 0], [250000, .02], [925000, .05], [1500000, .10], [Infinity, .12]];
  var FTB = [[300000, 0], [500000, .05]];
  var NONRES = [[150000, 0], [250000, .02], [Infinity, .05]];
  function sdlt(p, kind, buyer, nonres) {
    if (kind === "com") return slices(p, NONRES);
    var t;
    if (buyer === "ftb" && p <= 500000) t = slices(p, FTB);
    else t = slices(p, STD);
    if (buyer === "add" && p >= 40000) t += p * 0.05;
    if (nonres) t += p * 0.02;
    return t;
  }

  var conv = $("#p-conv");
  if (conv) {
    var price = $("#price", conv);
    var calc = function () {
      var side = conv.side.value, kind = conv.kind.value;
      var buy = side === "buy", res = kind === "res";
      $$(".res-only", conv).forEach(function (el) { el.classList.toggle("is-hidden", !res); });
      $$(".buy-res", conv).forEach(function (el) { el.classList.toggle("is-hidden", !(buy && res)); });
      $$(".buy-only", conv).forEach(function (el) { el.classList.toggle("is-hidden", !buy); });
      var p = parseInt((price.value || "").replace(/[^\d]/g, ""), 10) || 0;
      if (!p) {
        $("#o-fee").textContent = "–"; $("#o-total").textContent = "–"; $("#o-sdlt").textContent = "–";
        $("#o-note").textContent = T.enter; return;
      }
      var f = bandFee(res ? RES : COM, p), fee = f.fee, notes = [];
      if (f.pct) notes.push(T.pct);
      if (res && conv.lease.checked) { fee += 150; notes.push(T.extra_lease); }
      if (res && buy && conv.newbuild.checked) { fee += 200; notes.push(T.extra_new); }
      $("#o-fee").textContent = gbp(fee);
      $("#o-note").textContent = "+ " + T.vat + " " + gbp(fee * 0.2) + (notes.length ? " · " + notes.join(" · ") : "");
      $("#o-total").textContent = gbp(fee * 1.2);
      if (buy) {
        $("#o-sdlt-l").textContent = T.sdlt;
        $("#o-sdlt").textContent = gbp(sdlt(p, kind, conv.buyer.value, conv.nonres.checked));
      } else {
        $("#o-sdlt-l").textContent = T.nosdlt;
        $("#o-sdlt").textContent = "£0";
      }
      conv.dataset.summary = T.q_conv + ": " + (buy ? "buy" : "sell") + ", " + (res ? "residential" : "commercial") + ", " + gbp(p) +
        (res && conv.lease.checked ? ", leasehold" : "") + (res && buy && conv.newbuild.checked ? ", new build" : "") +
        " (" + gbp(fee) + " + VAT)";
    };
    price.addEventListener("input", function () {
      var digits = price.value.replace(/[^\d]/g, "").slice(0, 9);
      price.value = digits ? parseInt(digits, 10).toLocaleString("en-GB") : "";
      calc();
    });
    conv.addEventListener("change", calc);
    conv.addEventListener("submit", function (e) { e.preventDefault(); });
    calc();
  }

  var imm = $("#imm");
  if (imm) {
    var icalc = function () {
      var v = parseInt(imm.value, 10);
      if (!v) { $("#i-fee").textContent = "–"; $("#i-total").textContent = "–"; $("#i-note").textContent = T.pick; return; }
      $("#i-fee").textContent = gbp(v);
      $("#i-note").textContent = "+ " + T.vat + " " + gbp(v * 0.2);
      $("#i-total").textContent = gbp(v * 1.2);
      $("#p-imm").dataset.summary = T.q_imm + ": " + imm.options[imm.selectedIndex].text + " (" + gbp(v) + " + VAT)";
    };
    imm.addEventListener("change", icalc);
    $("#p-imm").addEventListener("submit", function (e) { e.preventDefault(); });
    icalc();
  }

  /* "Ask for this quote" pre-fills the enquiry */
  $$("#o-ask, #i-ask").forEach(function (a) {
    a.addEventListener("click", function () {
      var panel = a.closest(".tool__panel"), msg = $("#enquiry textarea");
      if (panel && panel.dataset.summary && msg && msg.value.indexOf(panel.dataset.summary) === -1) {
        msg.value = (msg.value ? msg.value + "\n" : "") + panel.dataset.summary + "\n";
      }
    });
  });

  /* enquiry form -> mailto */
  var form = $("#enquiry");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var bad = [];
      ["name", "phone", "msg"].forEach(function (n) {
        var el = form.elements[n], ok = el.value.trim().length > 1;
        el.setAttribute("aria-invalid", ok ? "false" : "true");
        if (!ok) bad.push(el);
      });
      $("#form-err").hidden = !bad.length;
      if (bad.length) { bad[0].focus(); return; }
      var f = form.elements;
      var body = "Name: " + f.name.value + "\nPhone: " + f.phone.value + (f.email.value ? "\nEmail: " + f.email.value : "") +
        "\nOffice: " + f.office.value + "\nLanguage: " + f.language.value + "\n\n" + f.msg.value;
      location.href = "mailto:" + form.dataset.to + "?subject=" + encodeURIComponent("Enquiry: " + f.name.value) + "&body=" + encodeURIComponent(body);
    });
  }
})();
