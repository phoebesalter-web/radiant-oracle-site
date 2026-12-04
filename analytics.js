/* Anonymous, cookie-free visit counting with GoatCounter (loaded on every page that includes it).
   - Does nothing for visitors whose browser sends Do Not Track or Global Privacy Control.
   - Records only page paths and event names (e.g. "key-drawn-12"). Never any text a visitor writes.
   - Custom events are sent with event:true, so they are NOT counted as extra page views. */
(function () {
  var optedOut = navigator.doNotTrack === '1' || window.doNotTrack === '1' ||
                 navigator.msDoNotTrack === '1' || navigator.globalPrivacyControl === true;

  if (optedOut) {
    // Stop GoatCounter's own page view and click tracking for this visitor.
    window.goatcounter = { no_onload: true, no_events: true };
  }

  // window.track('event-name', 'Readable title') records one anonymous event.
  window.track = function (name, title) {
    if (optedOut) return;
    try {
      if (window.goatcounter && typeof window.goatcounter.count === 'function') {
        window.goatcounter.count({ path: name, title: title || name, event: true });
      }
    } catch (e) { /* analytics must never get in the way of the experience */ }
  };
})();
