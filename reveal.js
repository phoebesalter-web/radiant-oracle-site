/* Four-stage progressive reveal, shared by every Key page.
   Without JavaScript the whole journey is simply shown. */
(function () {
  var journey = document.getElementById('journey');
  if (!journey) return;
  var stages = journey.querySelectorAll('[data-rx-stage]');
  var wraps = journey.querySelectorAll('.rx-next');
  var meet = document.getElementById('rx-meet');
  var invite = document.getElementById('rx-invite');
  var last = document.getElementById('rx-back');
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  stages.forEach(function (el) { el.hidden = true; });
  if (meet) meet.hidden = true;
  if (invite) invite.hidden = true;
  wraps.forEach(function (w) { w.hidden = true; });
  if (wraps.length) wraps[0].hidden = false;

  // Bring the new heading to a comfortable reading position: clear of the browser
  // toolbar, with its first lines visible beneath it.
  function bringIntoView(el) {
    var vh = (window.visualViewport && window.visualViewport.height) || window.innerHeight;
    var gap = Math.max(80, Math.round(vh * 0.16));
    var top = el.getBoundingClientRect().top + window.pageYOffset - gap;
    window.scrollTo({ top: Math.max(0, top), behavior: calm ? 'auto' : 'smooth' });
  }

  wraps.forEach(function (wrap, n) {
    var btn = wrap.querySelector('.rx-btn');
    btn.addEventListener('click', function () {
      var stage = document.getElementById(wrap.getAttribute('data-rx-reveals'));
      stage.hidden = false;
      stage.classList.add('rx-in');
      btn.setAttribute('aria-expanded', 'true');
      wrap.hidden = true;
      if (wraps[n + 1]) wraps[n + 1].hidden = false;
      if (stage === last) {
        // Anonymous count of visitors who reach the final stage (no text is ever sent).
        if (window.track) {
          var key = journey.getAttribute('data-key');
          window.track('come-back-revealed', 'Come Back to Yourself revealed');
          window.track('come-back-key-' + key, 'Come Back to Yourself: Key ' + key);
        }
        // After the final stage: three gentle invitations, then a little more about Phoebe.
        [invite, meet].forEach(function (el) { if (el) { el.hidden = false; el.classList.add('rx-in'); } });
      }
      var label = stage.querySelector('.label');
      if (label) label.focus({ preventScroll: true });
      bringIntoView(stage);
    });
  });
})();
