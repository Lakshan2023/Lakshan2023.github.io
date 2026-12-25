(function(){
  var root=document.documentElement;
  var key='lakshan-site-theme';
  var saved;
  try{saved=localStorage.getItem(key)}catch(error){}
  if(saved==='light'||saved==='dark')root.dataset.theme=saved;
  function update(button){
    var dark=root.dataset.theme?root.dataset.theme==='dark':window.matchMedia('(prefers-color-scheme: dark)').matches;
    button.innerHTML=dark
      ?'<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.42 1.42m11.3 11.3 1.42 1.42M2 12h2m16 0h2M4.93 19.07l1.42-1.42m11.3-11.3 1.42-1.42"/></svg>'
      :'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20.2 15.4A8.5 8.5 0 0 1 8.6 3.8 8.5 8.5 0 1 0 20.2 15.4Z"/></svg>';
    button.setAttribute('aria-label',dark?'Switch to light mode':'Switch to dark mode');
    button.setAttribute('aria-pressed',String(dark));
    button.title=dark?'Switch to light mode':'Switch to dark mode';
  }
  document.querySelectorAll('.theme-toggle').forEach(function(button){
    update(button);
    button.addEventListener('click',function(){
      var dark=root.dataset.theme?root.dataset.theme==='dark':window.matchMedia('(prefers-color-scheme: dark)').matches;
      root.dataset.theme=dark?'light':'dark';
      try{localStorage.setItem(key,root.dataset.theme)}catch(error){}
      update(button);
    });
  });
})();
