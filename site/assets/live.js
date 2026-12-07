/* Live Hub visit reporter for We Fitt. Tells the owner's private app that a page was viewed and for how long.
   Stores nothing on the visitor's device and never changes the page. */
(function () {
  try {
    var HUB = "https://live-hub.nicholas-griffith-uk.workers.dev/e/beacon";
    try { if (window.localStorage && localStorage.getItem("lh_optout") === "1") return; } catch (e) {}
    var pv = Math.random().toString(36).slice(2) + Date.now().toString(36);
    var t0 = Date.now(), sentLeave = false;
    var send = function (data) {
      var body = JSON.stringify(data);
      if (navigator.sendBeacon) navigator.sendBeacon(HUB, body);
      else if (window.fetch) fetch(HUB, { method: "POST", body: body, keepalive: true, mode: "cors" });
    };
    send({ type: "view", vid: "", pv: pv, path: location.pathname, search: location.search, ref: document.referrer });
    var leave = function () {
      if (sentLeave) return; sentLeave = true;
      send({ type: "leave", pv: pv, ms: Date.now() - t0 });
    };
    document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") leave(); });
    window.addEventListener("pagehide", leave);
  } catch (e) { /* reporting must never affect the page */ }
})();
