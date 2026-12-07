(function () {
  var KEY = "whichcarfit-consent";
  var banner = document.getElementById("consent-banner");
  if (!banner) return;
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };

  function show() {
    banner.hidden = false;
  }
  function hide() {
    banner.hidden = true;
  }
  function grant() {
    try { localStorage.setItem(KEY, "granted"); } catch (e) {}
    window.gtag("consent", "update", { analytics_storage: "granted" });
    hide();
  }
  function deny() {
    try { localStorage.setItem(KEY, "denied"); } catch (e) {}
    window.gtag("consent", "update", { analytics_storage: "denied" });
    hide();
  }
  var accept = document.getElementById("consent-accept");
  var reject = document.getElementById("consent-reject");
  if (accept) accept.addEventListener("click", grant);
  if (reject) reject.addEventListener("click", deny);
  var settings = document.getElementById("cookie-settings");
  if (settings) {
    settings.addEventListener("click", function (e) {
      e.preventDefault();
      show();
      if (accept) accept.focus();
    });
  }
  var choice = null;
  try { choice = localStorage.getItem(KEY); } catch (e) {}
  if (choice === "granted" || choice === "denied") hide();
  else show();
})();
