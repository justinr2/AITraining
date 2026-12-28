/* ===== DP-600 Study Guide — interactive app ===== */
(function(){
  "use strict";
  var content = document.getElementById("content");
  var toc = document.getElementById("toc");
  var STORE = "dp600-progress-v1";
  var THEME_KEY = "msg-theme";
  var OLD_THEME_KEY = "dp600-theme";
  var SCALE_KEY = "msg-textscale";
  var SCALE_MIN = -2, SCALE_MAX = 3, SCALE_DEFAULT = 0;

  function safeGet(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } }
  function safeSet(k,v){ try{ localStorage.setItem(k, v); }catch(e){} }
  function clampScale(v){
    v = parseInt(v, 10);
    if(isNaN(v)) v = SCALE_DEFAULT;
    return Math.max(SCALE_MIN, Math.min(SCALE_MAX, v));
  }
  function savedTheme(){
    var theme = safeGet(THEME_KEY);
    if(theme !== "light" && theme !== "dark"){
      var old = safeGet(OLD_THEME_KEY);
      if(old === "light" || old === "dark"){
        theme = old;
        safeSet(THEME_KEY, theme);
      }
    }
    return theme === "dark" ? "dark" : "light";
  }
  function applyTheme(theme){
    document.documentElement.setAttribute("data-theme", theme === "dark" ? "dark" : "light");
  }
  function applyTextScale(step){
    step = clampScale(step);
    document.documentElement.setAttribute("data-textscale", String(step));
    return step;
  }
  var textScale = applyTextScale(safeGet(SCALE_KEY));
  applyTheme(savedTheme());

  /* ---------- Build Table of Contents ---------- */
  function slug(el, fb){ return el.id || fb; }
  var tocHtml = ['<div class="toc-h">Contents</div>','<ul>'];
  var objectives = [];
  content.querySelectorAll("h1, h2, section.objective > h3").forEach(function(h){
    if(h.tagName === "H1"){
      tocHtml.push('<li><a class="t1" href="#'+h.id+'">'+h.textContent.replace(/\s+/g," ").trim()+'</a></li>');
    } else if(h.tagName === "H2"){
      tocHtml.push('<li><a class="t2" href="#'+h.id+'">'+h.textContent.trim()+'</a></li>');
    } else { /* objective h3 */
      var sec = h.parentElement;
      var id = sec.id || h.id;
      objectives.push(id);
      tocHtml.push('<li class="obj" data-obj="'+id+'">'+
        '<input type="checkbox" title="Mark complete" data-check="'+id+'">'+
        '<a href="#'+id+'">'+h.textContent.trim()+'</a></li>');
    }
  });
  tocHtml.push('</ul>');
  toc.innerHTML = tocHtml.join("");

  /* ---------- Progress (localStorage) ---------- */
  var done = {};
  try{ done = JSON.parse(localStorage.getItem(STORE)) || {}; }catch(e){ done = {}; }
  var indicator = document.getElementById("progress-indicator");
  function refreshProgress(){
    var c = 0;
    objectives.forEach(function(id){ if(done[id]) c++; });
    if(indicator) indicator.textContent = "Progress: " + c + " / " + objectives.length;
  }
  toc.querySelectorAll("input[data-check]").forEach(function(cb){
    var id = cb.getAttribute("data-check");
    cb.checked = !!done[id];
    cb.closest(".obj").classList.toggle("done", !!done[id]);
    cb.addEventListener("change", function(){
      done[id] = cb.checked;
      cb.closest(".obj").classList.toggle("done", cb.checked);
      try{ localStorage.setItem(STORE, JSON.stringify(done)); }catch(e){}
      refreshProgress();
    });
  });
  refreshProgress();

  /* ---------- Audio playlist, when a guide has one ---------- */
  var audio = document.getElementById("audio-player");
  if(audio){
    var tracks = [].slice.call(document.querySelectorAll("#audio-tracks a"));
    var trackList = document.getElementById("audio-tracks");
    var trackGroups = tracks.map(function(track){
      var section = document.getElementById(track.dataset.objective);
      var group = section && section.closest("section.skillgroup");
      var domain = group && group.closest("section.domain");
      return {
        group: group,
        domain: domain,
        groupHeading: group && group.querySelector(":scope > h2"),
        domainHeading: domain && domain.querySelector(":scope > h1")
      };
    });
    if(tracks.length && trackGroups.every(function(item){ return item.groupHeading && item.domainHeading; })){
      var groupedTracks = document.createElement("div");
      groupedTracks.id = "audio-tracks";
      var domains = new Map(), groups = new Map();
      tracks.forEach(function(track, i){
        var item = trackGroups[i];
        if(!domains.has(item.domain)){
          var domainDetails = document.createElement("details");
          domainDetails.className = "audio-domain";
          var domainSummary = document.createElement("summary");
          var title = item.domainHeading.cloneNode(true);
          title.querySelectorAll(".weight").forEach(function(weight){ weight.remove(); });
          domainSummary.textContent = title.textContent.trim();
          domainDetails.appendChild(domainSummary);
          groupedTracks.appendChild(domainDetails);
          domains.set(item.domain, domainDetails);
        }
        if(!groups.has(item.group)){
          var groupDetails = document.createElement("details");
          groupDetails.className = "audio-group";
          var groupSummary = document.createElement("summary");
          groupSummary.textContent = item.groupHeading.textContent.trim();
          var list = document.createElement("ol");
          groupDetails.append(groupSummary, list);
          domains.get(item.domain).appendChild(groupDetails);
          groups.set(item.group, list);
        }
        groups.get(item.group).appendChild(track.parentElement);
      });
      trackList.replaceWith(groupedTracks);
    } else if(tracks.length){
      console.error("Audio lessons could not be grouped: an objective or its headings are missing.");
    }
    var previous = document.getElementById("audio-previous");
    var next = document.getElementById("audio-next");
    var speed = document.getElementById("audio-speed");
    var status = document.getElementById("audio-status");
    var current = document.getElementById("audio-current");
    var objective = document.getElementById("audio-objective");
    var download = document.getElementById("audio-download");
    var audioKey = "msg-audio-" + location.pathname;
    var autoplayBox = document.getElementById("audio-autoplay");
    var resumeBtn = document.getElementById("audio-resume");
    var autoplayKey = audioKey + "-autoplay";
    if(autoplayBox){
      autoplayBox.checked = safeGet(autoplayKey) !== "0";
      autoplayBox.addEventListener("change", function(){ safeSet(autoplayKey, autoplayBox.checked ? "1" : "0"); });
    }
    function autoplayOn(){ return !autoplayBox || autoplayBox.checked; }
    var index = 0, pendingTime = 0, lastSaved = 0, restored = null, inlinePlayers = [];
    function setAudioStatus(message){
      status.textContent = message;
      inlinePlayers.forEach(function(player){ player.message.textContent = player.index === index ? message : ""; });
    }
    function formatAudioTime(seconds){
      if(!Number.isFinite(seconds)) return "0:00";
      seconds = Math.floor(seconds);
      return Math.floor(seconds / 60) + ":" + String(seconds % 60).padStart(2, "0");
    }
    function updateInlinePlayers(){
      inlinePlayers.forEach(function(player){
        var selected = player.index === index;
        var playing = selected && !audio.paused && !audio.ended;
        player.button.innerHTML = playing
          ? '<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24"><path d="M6 4h4v16H6zm8 0h4v16h-4z"/></svg>'
          : '<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24"><path d="M7 3v18l14-9z"/></svg>';
        player.button.setAttribute("aria-label", (playing ? "Pause " : "Play ") + tracks[player.index].textContent);
        player.progress.textContent = selected && Number.isFinite(audio.duration)
          ? formatAudioTime(audio.currentTime) + " / " + formatAudioTime(audio.duration) : "";
        if(!selected) player.message.textContent = "";
      });
    }
    try { restored = JSON.parse(localStorage.getItem(audioKey)); }
    catch(e){ status.textContent = "Listening progress could not be restored on this browser."; }
    if(restored && typeof restored.src === "string"){
      var savedIndex = tracks.findIndex(function(track){ return track.getAttribute("href") === restored.src; });
      if(savedIndex >= 0) index = savedIndex;
      else restored = null;
    }
    function saveAudio(time){
      try {
        localStorage.setItem(audioKey, JSON.stringify({
          src: tracks[index].getAttribute("href"), time: time, speed: audio.playbackRate
        }));
      } catch(e){ setAudioStatus("Listening progress cannot be saved on this browser."); }
    }
    function playAudio(){
      var result = audio.play();
      if(result && result.catch) result.catch(function(){
        setAudioStatus("Playback could not start automatically. Press play to continue.");
      });
    }
    function selectTrack(newIndex, autoplay, resume){
      audio.pause();
      index = newIndex;
      var track = tracks[index];
      pendingTime = Number.isFinite(resume) && resume > 0 ? resume : 0;
      audio.src = track.href;
      audio.defaultPlaybackRate = Number(speed.value);
      audio.playbackRate = Number(speed.value);
      current.textContent = "Now selected: " + track.textContent;
      objective.href = "#" + track.dataset.objective;
      download.href = track.href;
      previous.disabled = index === 0;
      next.disabled = index === tracks.length - 1;
      tracks.forEach(function(link, i){
        if(i === index) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      });
      setAudioStatus("");
      lastSaved = 0;
      saveAudio(pendingTime);
      updateInlinePlayers();
      if("mediaSession" in navigator && "MediaMetadata" in window){
        var brand = document.querySelector(".brand");
        var artist = brand && brand.firstChild ? brand.firstChild.textContent.trim() + " Study Guide" : document.title;
        navigator.mediaSession.metadata = new MediaMetadata({title: track.textContent, artist: artist});
      }
      updateResume();
      if(autoplay) playAudio();
    }
    function updateResume(){
      if(!resumeBtn) return;
      var t = audio.paused ? (pendingTime || audio.currentTime || 0) : 0;
      resumeBtn.hidden = !audio.paused;
      resumeBtn.textContent = (t > 1 ? "Continue: " : "Play: ") + tracks[index].textContent + (t > 1 ? " (" + formatAudioTime(t) + ")" : "");
    }
    function updateSession(){
      if(!("mediaSession" in navigator)) return;
      try {
        navigator.mediaSession.playbackState = audio.paused ? "paused" : "playing";
        if(Number.isFinite(audio.duration) && audio.duration > 0 && navigator.mediaSession.setPositionState){
          navigator.mediaSession.setPositionState({
            duration: audio.duration, playbackRate: audio.playbackRate || 1,
            position: Math.min(audio.currentTime || 0, audio.duration)
          });
        }
      } catch(e){}
    }
    if(tracks.length){
      tracks.forEach(function(track, i){
        var section = document.getElementById(track.dataset.objective);
        if(!section) return;
        var heading = section.querySelector("h3");
        if(!heading) return;
        var box = document.createElement("div");
        box.className = "audio-pilot";
        var label = document.createElement("strong");
        label.textContent = "Audio lesson:";
        var button = document.createElement("button");
        button.type = "button";
        var progress = document.createElement("span");
        progress.className = "audio-inline-status";
        var message = document.createElement("span");
        message.className = "audio-inline-status";
        message.setAttribute("role", "status");
        box.append(label, button, progress, message);
        heading.insertAdjacentElement("afterend", box);
        inlinePlayers.push({index: i, button: button, progress: progress, message: message});
        button.addEventListener("click", function(){
          if(index !== i) selectTrack(i, true, 0);
          else if(audio.paused || audio.ended) playAudio();
          else audio.pause();
        });
      });
      if(restored && ["0.75","1","1.25","1.5","2"].indexOf(String(restored.speed)) >= 0){
        speed.value = String(restored.speed);
      }
      audio.playbackRate = Number(speed.value);
      selectTrack(index, false, restored && restored.time);
      tracks.forEach(function(track, i){
        track.addEventListener("click", function(e){ e.preventDefault(); selectTrack(i, true, 0); });
      });
      previous.addEventListener("click", function(){ if(index > 0) selectTrack(index - 1, true, 0); });
      next.addEventListener("click", function(){ if(index + 1 < tracks.length) selectTrack(index + 1, true, 0); });
      speed.addEventListener("change", function(){
        audio.defaultPlaybackRate = Number(speed.value);
        audio.playbackRate = Number(speed.value);
        saveAudio(audio.currentTime || pendingTime || 0);
      });
      audio.addEventListener("loadedmetadata", function(){
        if(pendingTime && Number.isFinite(audio.duration) && pendingTime < audio.duration - 1) audio.currentTime = pendingTime;
        pendingTime = 0;
        updateInlinePlayers();
      });
      audio.addEventListener("timeupdate", function(){
        if(Math.abs(audio.currentTime - lastSaved) >= 5){ lastSaved = audio.currentTime; saveAudio(audio.currentTime); updateSession(); }
        updateInlinePlayers();
      });
      audio.addEventListener("play", function(){ updateInlinePlayers(); updateResume(); updateSession(); });
      audio.addEventListener("pause", function(){
        if(!audio.ended && audio.readyState > 0) saveAudio(audio.currentTime || 0);
        updateInlinePlayers(); updateResume(); updateSession();
      });
      audio.addEventListener("loadedmetadata", updateSession);
      audio.addEventListener("seeked", updateSession);
      audio.addEventListener("ended", function(){
        saveAudio(0);
        if(index + 1 < tracks.length) selectTrack(index + 1, autoplayOn(), 0);
        else updateInlinePlayers();
      });
      document.addEventListener("visibilitychange", function(){
        if(document.visibilityState === "hidden" && audio.readyState > 0 && !audio.ended) saveAudio(audio.currentTime || 0);
      });
      if(resumeBtn) resumeBtn.addEventListener("click", function(){ playAudio(); });
      audio.addEventListener("error", function(){ setAudioStatus("This lesson could not be loaded. Check your connection or try the download link."); });
      window.addEventListener("pagehide", function(){ saveAudio(audio.ended ? 0 : (audio.currentTime || pendingTime || 0)); });
      if("mediaSession" in navigator){
        try {
          navigator.mediaSession.setActionHandler("previoustrack", function(){ if(index > 0) selectTrack(index - 1, true, 0); });
          navigator.mediaSession.setActionHandler("nexttrack", function(){ if(index + 1 < tracks.length) selectTrack(index + 1, true, 0); });
          navigator.mediaSession.setActionHandler("play", function(){ playAudio(); });
          navigator.mediaSession.setActionHandler("pause", function(){ audio.pause(); });
          navigator.mediaSession.setActionHandler("seekbackward", function(d){ audio.currentTime = Math.max(0, audio.currentTime - ((d && d.seekOffset) || 15)); });
          navigator.mediaSession.setActionHandler("seekforward", function(d){ audio.currentTime = Math.min(audio.duration || Infinity, audio.currentTime + ((d && d.seekOffset) || 15)); });
          navigator.mediaSession.setActionHandler("seekto", function(d){ if(d && Number.isFinite(d.seekTime)) audio.currentTime = d.seekTime; });
        } catch(e){ status.textContent = "Device track controls are unavailable; use the playlist buttons instead."; }
      }
    }
  }

  /* ---------- Car mode: long continuous sections + keep-awake ---------- */
  var car = document.getElementById("car-player");
  if(car){
    var carLinks = [].slice.call(document.querySelectorAll("#car-tracks a"));
    var carKey = "msg-car-" + location.pathname;
    var carIdx = 0, carPending = 0, carLast = 0, carWanted = false, carLock = null;
    var carStatus = document.getElementById("car-status");
    var carCurrent = document.getElementById("car-current");
    var carResume = document.getElementById("car-resume");
    var carWake = document.getElementById("car-wake");
    var carSpeed = document.getElementById("car-speed");
    var carPrev = document.getElementById("car-previous");
    var carNext = document.getElementById("car-next");
    function carFmt(s){ s = Math.floor(s || 0); return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); }
    function carSave(t){
      safeSet(carKey, JSON.stringify({src: carLinks[carIdx].getAttribute("href"), time: t, speed: car.playbackRate, wake: !!(carWake && carWake.checked)}));
    }
    function carPlay(){
      var r = car.play();
      if(r && r.catch) r.catch(function(){ carStatus.textContent = "Playback could not start. Press play to continue."; });
    }
    function carButton(){
      var t = car.paused ? (carPending || car.currentTime || 0) : 0;
      carResume.hidden = !car.paused;
      carResume.textContent = (t > 1 ? "Continue: " : "Play: ") + carLinks[carIdx].dataset.title + (t > 1 ? " (" + carFmt(t) + ")" : "");
    }
    function carSession(){
      if(!("mediaSession" in navigator)) return;
      try {
        navigator.mediaSession.playbackState = car.paused ? "paused" : "playing";
        if(Number.isFinite(car.duration) && car.duration > 0 && navigator.mediaSession.setPositionState){
          navigator.mediaSession.setPositionState({duration: car.duration, playbackRate: car.playbackRate || 1, position: Math.min(car.currentTime || 0, car.duration)});
        }
      } catch(e){}
    }
    function carSelect(i, play, resume){
      car.pause();
      carIdx = i;
      carPending = resume > 0 ? resume : 0;
      car.src = carLinks[i].href;
      car.defaultPlaybackRate = car.playbackRate = Number(carSpeed.value);
      carCurrent.textContent = "Now selected: " + carLinks[i].dataset.title;
      carPrev.disabled = i === 0;
      carNext.disabled = i === carLinks.length - 1;
      carLinks.forEach(function(a, k){ if(k === i) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
      carLast = 0;
      carSave(carPending);
      carButton();
      if("mediaSession" in navigator && "MediaMetadata" in window){
        navigator.mediaSession.metadata = new MediaMetadata({title: carLinks[i].dataset.title, artist: document.title});
      }
      if(play) carPlay();
    }
    function wakeOn(){
      if(!("wakeLock" in navigator) || !carWake.checked || carLock) return;
      navigator.wakeLock.request("screen").then(function(l){
        carLock = l;
        l.addEventListener("release", function(){ carLock = null; });
      }).catch(function(){ carStatus.textContent = "Keep-screen-on is not available right now."; });
    }
    function wakeOff(){ if(carLock){ carLock.release(); carLock = null; } }
    if(carWake && !("wakeLock" in navigator)){ carWake.disabled = true; carWake.parentElement.title = "Not supported by this browser"; }
    var saved = null;
    try { saved = JSON.parse(localStorage.getItem(carKey)); } catch(e){}
    var start = 0;
    if(saved && typeof saved.src === "string"){
      var si = carLinks.findIndex(function(a){ return a.getAttribute("href") === saved.src; });
      if(si >= 0) start = si; else saved = null;
    }
    if(saved && ["0.75","1","1.25","1.5","2"].indexOf(String(saved.speed)) >= 0) carSpeed.value = String(saved.speed);
    if(saved && saved.wake && !carWake.disabled) carWake.checked = true;
    carSelect(start, false, saved && saved.time);
    carLinks.forEach(function(a, i){ a.addEventListener("click", function(e){ e.preventDefault(); carSelect(i, true, 0); }); });
    carPrev.addEventListener("click", function(){ if(carIdx > 0) carSelect(carIdx - 1, true, 0); });
    carNext.addEventListener("click", function(){ if(carIdx + 1 < carLinks.length) carSelect(carIdx + 1, true, 0); });
    carResume.addEventListener("click", carPlay);
    carSpeed.addEventListener("change", function(){ car.defaultPlaybackRate = car.playbackRate = Number(carSpeed.value); carSave(car.currentTime || carPending || 0); });
    carWake.addEventListener("change", function(){ carSave(car.currentTime || carPending || 0); if(carWake.checked && !car.paused) wakeOn(); else wakeOff(); });
    car.addEventListener("loadedmetadata", function(){
      if(carPending && Number.isFinite(car.duration) && carPending < car.duration - 1) car.currentTime = carPending;
      carPending = 0; carButton(); carSession();
    });
    car.addEventListener("timeupdate", function(){
      if(Math.abs(car.currentTime - carLast) >= 5){ carLast = car.currentTime; carSave(car.currentTime); carSession(); }
    });
    car.addEventListener("play", function(){
      carWanted = true;
      if(audio && !audio.paused) audio.pause();
      carButton(); carSession(); wakeOn();
    });
    car.addEventListener("pause", function(){
      if(!car.ended && car.readyState > 0) carSave(car.currentTime || 0);
      carButton(); carSession(); wakeOff();
    });
    car.addEventListener("seeked", carSession);
    car.addEventListener("ended", function(){
      carSave(0);
      if(carIdx + 1 < carLinks.length) carSelect(carIdx + 1, true, 0);
      else { carWanted = false; carButton(); }
    });
    car.addEventListener("error", function(){ carStatus.textContent = "This section could not be loaded. Check your connection."; });
    document.addEventListener("visibilitychange", function(){
      if(document.visibilityState === "hidden"){
        if(car.readyState > 0 && !car.ended) carSave(car.currentTime || 0);
      } else {
        if(!car.paused) wakeOn();
        if(carWanted && car.paused && !car.ended && car.readyState > 0 && userPausedCar === false) carPlay();
      }
    });
    var userPausedCar = false;
    car.addEventListener("pause", function(){ userPausedCar = document.visibilityState === "visible" && car.dataset.sys !== "1"; });
    car.addEventListener("play", function(){ userPausedCar = false; });
    window.addEventListener("pagehide", function(){ carSave(car.ended ? 0 : (car.currentTime || carPending || 0)); });
    if("mediaSession" in navigator){
      try {
        navigator.mediaSession.setActionHandler("play", carPlay);
        navigator.mediaSession.setActionHandler("pause", function(){ car.pause(); });
        navigator.mediaSession.setActionHandler("previoustrack", function(){ if(carIdx > 0) carSelect(carIdx - 1, true, 0); });
        navigator.mediaSession.setActionHandler("nexttrack", function(){ if(carIdx + 1 < carLinks.length) carSelect(carIdx + 1, true, 0); });
        navigator.mediaSession.setActionHandler("seekbackward", function(d){ car.currentTime = Math.max(0, car.currentTime - ((d && d.seekOffset) || 15)); });
        navigator.mediaSession.setActionHandler("seekforward", function(d){ car.currentTime = Math.min(car.duration || Infinity, car.currentTime + ((d && d.seekOffset) || 15)); });
        navigator.mediaSession.setActionHandler("seekto", function(d){ if(d && Number.isFinite(d.seekTime)) car.currentTime = d.seekTime; });
      } catch(e){}
    }
    if(audio) audio.addEventListener("play", function(){ if(!car.paused) car.pause(); });
  }

  /* ---------- Collapsible objectives ---------- */
  content.querySelectorAll("section.objective > h3").forEach(function(h){
    h.addEventListener("click", function(){ h.parentElement.classList.toggle("collapsed"); });
  });
  var collapsed = false;
  var caBtn = document.getElementById("collapse-btn");
  if(caBtn) caBtn.addEventListener("click", function(){
    collapsed = !collapsed;
    content.querySelectorAll("section.objective").forEach(function(s){ s.classList.toggle("collapsed", collapsed); });
    caBtn.textContent = collapsed ? "Expand all" : "Collapse all";
  });

  /* ---------- Copy buttons ---------- */
  content.querySelectorAll("div.code").forEach(function(box){
    var code = box.querySelector("code"); if(!code) return;
    var btn = document.createElement("button");
    btn.className = "copy-btn"; btn.textContent = "Copy";
    btn.addEventListener("click", function(){
      var txt = code.innerText;
      navigator.clipboard.writeText(txt).then(function(){
        btn.textContent = "Copied"; btn.classList.add("copied");
        setTimeout(function(){ btn.textContent = "Copy"; btn.classList.remove("copied"); }, 1400);
      });
    });
    box.appendChild(btn);
  });

  /* ---------- Search / filter ---------- */
  var search = document.getElementById("search");
  var noresults = document.getElementById("noresults");
  function clearMarks(root){
    root.querySelectorAll("mark").forEach(function(m){
      var p = m.parentNode; p.replaceChild(document.createTextNode(m.textContent), m); p.normalize();
    });
  }
  var searchT;
  if(search) search.addEventListener("input", function(){
    clearTimeout(searchT); searchT = setTimeout(runSearch, 140);
  });
  function runSearch(){
    var q = search.value.trim().toLowerCase();
    clearMarks(content);
    var objs = content.querySelectorAll("section.objective");
    var anyVisible = false;
    if(!q){
      content.querySelectorAll(".hidden").forEach(function(e){ e.classList.remove("hidden"); });
      objs.forEach(function(o){ o.classList.remove("collapsed"); });
      noresults.style.display = "none"; return;
    }
    objs.forEach(function(o){
      var hit = o.textContent.toLowerCase().indexOf(q) !== -1;
      o.classList.toggle("hidden", !hit);
      o.classList.remove("collapsed");
      if(hit) anyVisible = true;
    });
    /* hide empty skillgroups / domains */
    content.querySelectorAll("section.skillgroup").forEach(function(g){
      var vis = g.querySelector("section.objective:not(.hidden)");
      var hasNonObj = g.querySelectorAll("table.cmp, .code").length && g.textContent.toLowerCase().indexOf(q)!==-1 && !g.querySelector("section.objective");
      g.classList.toggle("hidden", !vis && !hasNonObj);
      if(vis||hasNonObj) anyVisible = true;
    });
    content.querySelectorAll("section.domain").forEach(function(d){
      var vis = d.querySelector("section.objective:not(.hidden), section.skillgroup:not(.hidden)");
      d.classList.toggle("hidden", !vis);
    });
    noresults.style.display = anyVisible ? "none" : "block";
  }

  /* ---------- Scroll-spy ---------- */
  var links = {};
  toc.querySelectorAll("a").forEach(function(a){ links[a.getAttribute("href").slice(1)] = a; });
  var spyTargets = [].slice.call(content.querySelectorAll("h1, h2, section.objective"));
  var spyT;
  function spy(){
    var pos = window.scrollY + 120, cur = null;
    for(var i=0;i<spyTargets.length;i++){ if(spyTargets[i].offsetTop <= pos) cur = spyTargets[i]; }
    toc.querySelectorAll("a.active").forEach(function(a){ a.classList.remove("active"); });
    if(cur){
      var id = cur.id || (cur.querySelector("[id]") && cur.querySelector("[id]").id);
      if(links[id]){ links[id].classList.add("active");
        if(links[id].getBoundingClientRect){} }
    }
  }
  window.addEventListener("scroll", function(){ clearTimeout(spyT); spyT = setTimeout(spy, 80); });
  spy();

  /* ---------- Appearance controls ---------- */
  var tb = document.getElementById("theme-btn");
  if(tb) tb.addEventListener("click", function(){
    var dark = document.documentElement.getAttribute("data-theme")==="dark";
    var next = dark ? "light" : "dark";
    applyTheme(next);
    safeSet(THEME_KEY, next);
  });
  var dec = document.getElementById("textdec");
  var inc = document.getElementById("textinc");
  if(dec) dec.addEventListener("click", function(){
    textScale = applyTextScale(textScale - 1);
    safeSet(SCALE_KEY, String(textScale));
  });
  if(inc) inc.addEventListener("click", function(){
    textScale = applyTextScale(textScale + 1);
    safeSet(SCALE_KEY, String(textScale));
  });

  /* ---------- Mobile menu + print ---------- */
  var mb = document.getElementById("menu-btn");
  if(mb) mb.addEventListener("click", function(){ toc.classList.toggle("open"); });
  toc.addEventListener("click", function(e){ if(e.target.tagName==="A") toc.classList.remove("open"); });
  var pb = document.getElementById("print-btn");
  if(pb) pb.addEventListener("click", function(){ window.print(); });
})();
