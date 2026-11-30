// Bigloong - Free Online Metronome for Piano
// Uses the Web Audio API look-ahead scheduler for accurate, drift-free timing.
(function () {
  'use strict';

  var root = document.getElementById('metronomeApp');
  if (!root) return;

  // ---- elements ----
  var bpmNumber = root.querySelector('#bpmNumber');
  var bpmRange = root.querySelector('#bpmRange');
  var bpmDown = root.querySelector('#bpmDown');
  var bpmUp = root.querySelector('#bpmUp');
  var beatsSel = root.querySelector('#beatsSel');
  var subPicker = root.querySelector('#subPicker');
  var soundSel = root.querySelector('#soundSel');
  var accentChk = root.querySelector('#accentChk');
  var volumeRange = root.querySelector('#volumeRange');
  var tapBtn = root.querySelector('#tapBtn');
  var playBtn = root.querySelector('#playBtn');
  var dots = root.querySelector('#beatDots');
  var pendulum = root.querySelector('#pendulum');
  var timerMin = root.querySelector('#timerMin');
  var timerInfo = root.querySelector('#timerInfo');
  var tempoName = root.querySelector('#tempoName');
  var presetWrap = root.querySelector('#tempoPresets');
  var fullscreenBtn = document.getElementById('fullscreenBtn');
  var metStage = document.getElementById('metStage');

  // ---- state ----
  var bpm = 100;
  var beats = 4;
  var subdivisions = 1;      // clicks per beat (shuffle = 2, uneven)
  var subMode = 'quarter';   // quarter | eighth | triplet | sixteenth | shuffle
  var sound = 'click';       // click | wood | beep
  var accentFirst = true;
  var volume = 0.7;
  var isPlaying = false;
  var audioCtx = null;
  var masterGain = null;
  var lookahead = 25;        // ms between scheduler ticks
  var scheduleAhead = 0.12;  // s of audio scheduled in advance
  var nextNoteTime = 0;
  var beat = 0;              // current beat in measure (0-based)
  var sub = 0;               // current subdivision within beat (0-based)
  var timerId = null;
  var rafId = null;
  var endAt = 0;             // Date.now() when practice timer expires (0 = none)
  var visualQueue = [];      // {time, beat, sub} for visual sync
  var tapTimes = [];

  var TEMPO_MARKS = [
    [20, 'Grave'], [40, 'Largo'], [52, 'Lento'], [60, 'Adagio'],
    [66, 'Adagietto'], [76, 'Andante'], [88, 'Moderato'], [100, 'Allegretto'],
    [112, 'Allegro'], [140, 'Vivace'], [160, 'Presto'], [188, 'Prestissimo']
  ];

  // ---- helpers ----
  function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

  function tempoLabel(b) {
    var name = TEMPO_MARKS[0][1];
    for (var i = 0; i < TEMPO_MARKS.length; i++) {
      if (b >= TEMPO_MARKS[i][0]) name = TEMPO_MARKS[i][1];
    }
    return name;
  }

  function subCountFor(mode) {
    if (mode === 'eighth' || mode === 'shuffle') return 2;
    if (mode === 'triplet') return 3;
    if (mode === 'sixteenth') return 4;
    return 1;
  }

  function setBpm(v) {
    bpm = clamp(Math.round(v), 20, 260);
    if (document.activeElement !== bpmNumber) bpmNumber.value = bpm;
    bpmRange.value = bpm;
    tempoName.textContent = tempoLabel(bpm);
    if (pendulum) {
      pendulum.style.animationDuration = (120 / bpm).toFixed(3) + 's';
    }
  }

  // Commit a typed BPM: clamp to 20-260 and sync everything.
  function commitBpmInput() {
    var raw = parseInt(bpmNumber.value, 10);
    setBpm(isNaN(raw) ? bpm : raw);
    bpmNumber.value = bpm; // normalise (e.g. strip letters, clamp, single digits)
  }

  function buildDots() {
    if (!dots) return;
    dots.innerHTML = '';
    for (var i = 0; i < beats; i++) {
      var d = document.createElement('span');
      d.className = 'beat-dot' + (i === 0 ? ' first' : '');
      dots.appendChild(d);
    }
  }

  // ---- audio ----
  function ensureAudio() {
    if (audioCtx) return;
    var AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) { alert('Your browser does not support the Web Audio API.'); return; }
    audioCtx = new AC();
    masterGain = audioCtx.createGain();
    masterGain.gain.value = volume;
    masterGain.connect(audioCtx.destination);
  }

  function clickAt(time, isAccent, isSub) {
    if (!audioCtx) return;
    var osc = audioCtx.createOscillator();
    var gain = audioCtx.createGain();
    osc.connect(gain);
    gain.connect(masterGain);

    var freq = sound === 'wood' ? 900 : sound === 'beep' ? 880 : 1100;
    if (isAccent) freq = sound === 'wood' ? 1250 : sound === 'beep' ? 1320 : 1750;
    if (isSub && !isAccent) freq *= 0.82;

    osc.type = sound === 'beep' ? 'sine' : sound === 'wood' ? 'triangle' : 'square';
    osc.frequency.setValueAtTime(freq, time);
    if (sound === 'wood') osc.frequency.exponentialRampToValueAtTime(freq * 0.6, time + 0.04);

    var peak = isAccent ? 1.0 : (isSub ? 0.34 : 0.62);
    var dur = sound === 'beep' ? 0.075 : 0.045;
    gain.gain.setValueAtTime(0.0001, time);
    gain.gain.linearRampToValueAtTime(peak, time + 0.002);
    gain.gain.exponentialRampToValueAtTime(0.0001, time + dur);

    osc.start(time);
    osc.stop(time + dur + 0.01);
  }

  function scheduleAheadNote() {
    var secondsPerBeat = 60 / bpm;
    while (nextNoteTime < audioCtx.currentTime + scheduleAhead) {
      var isAccent = accentFirst && (beat === 0 && sub === 0);
      var isSub = sub > 0;
      clickAt(nextNoteTime, isAccent, isSub);
      visualQueue.push({ time: nextNoteTime, beat: beat, sub: sub, subCount: subdivisions });

      // advance to next click, handling shuffle's long-short swing
      if (subMode === 'shuffle') {
        nextNoteTime += secondsPerBeat * (sub === 0 ? 2 / 3 : 1 / 3);
      } else {
        nextNoteTime += secondsPerBeat / subdivisions;
      }
      sub++;
      if (sub >= subdivisions) {
        sub = 0;
        beat++;
        if (beat >= beats) beat = 0;
      }
    }
  }

  function drawVisuals() {
    if (!isPlaying) return;
    var now = audioCtx ? audioCtx.currentTime : 0;
    var latest = null;
    while (visualQueue.length && visualQueue[0].time <= now + 0.01) {
      latest = visualQueue.shift();
    }
    if (latest && dots) {
      var all = dots.querySelectorAll('.beat-dot');
      all.forEach(function (d, i) { d.classList.toggle('active', i === latest.beat); });
    }
    rafId = requestAnimationFrame(drawVisuals);
  }

  function start() {
    ensureAudio();
    if (!audioCtx) return;
    if (audioCtx.state === 'suspended') audioCtx.resume();
    isPlaying = true;
    beat = 0; sub = 0;
    nextNoteTime = audioCtx.currentTime + 0.08;
    visualQueue = [];
    masterGain.gain.value = volume;
    if (timerMin && timerMin.value && parseFloat(timerMin.value) > 0) {
      endAt = Date.now() + parseFloat(timerMin.value) * 60000;
    } else {
      endAt = 0;
    }
    updateTimerInfo();
    scheduleAheadNote();
    timerId = setInterval(scheduleAheadNote, lookahead);
    rafId = requestAnimationFrame(drawVisuals);
    playBtn.textContent = 'Stop';
    playBtn.classList.add('playing');
    if (pendulum) pendulum.classList.add('swinging');
  }

  function stop() {
    isPlaying = false;
    clearInterval(timerId); timerId = null;
    cancelAnimationFrame(rafId); rafId = null;
    endAt = 0;
    visualQueue = [];
    if (playBtn) { playBtn.textContent = 'Start'; playBtn.classList.remove('playing'); }
    if (pendulum) pendulum.classList.remove('swinging');
    if (dots) dots.querySelectorAll('.beat-dot').forEach(function (d) { d.classList.remove('active'); });
    updateTimerInfo();
  }

  function toggle() { isPlaying ? stop() : start(); }

  function updateTimerInfo() {
    if (!timerInfo) return;
    if (endAt) {
      timerInfo.textContent = 'Practice timer running - click Stop to finish early.';
    } else if (timerMin && timerMin.value) {
      timerInfo.textContent = 'Timer set for ' + timerMin.value + ' minute' + (parseFloat(timerMin.value) === 1 ? '' : 's') + '.';
    } else {
      timerInfo.textContent = '';
    }
  }

  function tap() {
    var now = performance.now();
    if (tapTimes.length && now - tapTimes[tapTimes.length - 1] > 2200) tapTimes = [];
    tapTimes.push(now);
    if (tapTimes.length > 5) tapTimes.shift();
    if (tapTimes.length >= 2) {
      var sum = 0;
      for (var i = 1; i < tapTimes.length; i++) sum += tapTimes[i] - tapTimes[i - 1];
      var avg = sum / (tapTimes.length - 1);
      setBpm(60000 / avg);
    }
    tapBtn.classList.add('tapped');
    setTimeout(function () { tapBtn.classList.remove('tapped'); }, 120);
  }

  // ---- events ----
  bpmRange.addEventListener('input', function () { setBpm(bpmRange.value); });
  bpmDown.addEventListener('click', function () { setBpm(bpm - 1); });
  bpmUp.addEventListener('click', function () { setBpm(bpm + 1); });

  // BPM number is directly editable: select all on focus, filter to digits,
  // apply on Enter/blur.
  if (bpmNumber) {
    bpmNumber.addEventListener('focus', function () {
      if (bpmNumber.select) bpmNumber.select();
    });
    bpmNumber.addEventListener('input', function () {
      bpmNumber.value = bpmNumber.value.replace(/[^0-9]/g, '').slice(0, 3);
    });
    bpmNumber.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { e.preventDefault(); commitBpmInput(); bpmNumber.blur(); }
      else if (e.key === 'Escape') { bpmNumber.value = bpm; bpmNumber.blur(); }
    });
    bpmNumber.addEventListener('blur', commitBpmInput);
  }

  // Fullscreen toggle on the metronome stage so the toolbar/button stays visible.
  if (fullscreenBtn && metStage) {
    fullscreenBtn.addEventListener('click', function () {
      var fsEl = document.fullscreenElement || document.webkitFullscreenElement;
      if (fsEl) {
        if (document.exitFullscreen) document.exitFullscreen();
        else if (document.webkitExitFullscreen) document.webkitExitFullscreen();
      } else {
        if (metStage.requestFullscreen) metStage.requestFullscreen();
        else if (metStage.webkitRequestFullscreen) metStage.webkitRequestFullscreen();
      }
    });
    function syncFullscreenLabel() {
      var on = !!(document.fullscreenElement || document.webkitFullscreenElement);
      var label = fullscreenBtn.querySelector('.met-fs-label');
      if (label) label.textContent = on ? 'Exit Fullscreen' : 'Open Fullscreen';
      fullscreenBtn.setAttribute('aria-label', on ? 'Exit fullscreen mode' : 'Open fullscreen mode');
    }
    document.addEventListener('fullscreenchange', syncFullscreenLabel);
    document.addEventListener('webkitfullscreenchange', syncFullscreenLabel);
  }
  beatsSel.addEventListener('change', function () {
    beats = parseInt(beatsSel.value, 10); buildDots();
  });
  if (subPicker) {
    subPicker.addEventListener('click', function (e) {
      var btn = e.target.closest('.met-sub-opt');
      if (!btn) return;
      subMode = btn.getAttribute('data-sub');
      subdivisions = subCountFor(subMode);
      subPicker.querySelectorAll('.met-sub-opt').forEach(function (o) {
        var on = o === btn;
        o.classList.toggle('active', on);
        o.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
    });
  }
  soundSel.addEventListener('change', function () { sound = soundSel.value; });
  accentChk.addEventListener('change', function () { accentFirst = accentChk.checked; });
  volumeRange.addEventListener('input', function () {
    volume = parseFloat(volumeRange.value) / 100;
    if (masterGain) masterGain.gain.value = volume;
  });
  tapBtn.addEventListener('click', tap);
  playBtn.addEventListener('click', toggle);
  if (timerMin) timerMin.addEventListener('input', updateTimerInfo);

  if (presetWrap) {
    presetWrap.addEventListener('click', function (e) {
      var b = e.target.getAttribute('data-bpm');
      if (b) setBpm(b);
    });
  }

  document.addEventListener('keydown', function (e) {
    var tag = (e.target && e.target.tagName) || '';
    if (/INPUT|SELECT|TEXTAREA|BUTTON/.test(tag)) return;
    if (e.code === 'Space') { e.preventDefault(); toggle(); }
    else if (e.key && (e.key === 't' || e.key === 'T')) { e.preventDefault(); tap(); }
  });

  // check practice timer on a slow interval
  setInterval(function () {
    if (isPlaying && endAt && Date.now() >= endAt) stop();
  }, 500);

  // ---- init ----
  setBpm(100);
  buildDots();
})();
