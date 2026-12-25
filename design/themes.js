/* Shared appearance preferences; independent of game progress and assessment. */
(function(){
 const key='heat-transfer-games-theme-v1';
 const valid=['laboratory','engineering','classroom'];
 let current='laboratory';
 try{const stored=localStorage.getItem(key);if(valid.includes(stored))current=stored}catch{}
 const root=document.documentElement;
 root.dataset.theme=current;
 window.htColor=function(name){return getComputedStyle(root).getPropertyValue('--'+name).trim()};
 function connect(){
  const picker=document.getElementById('themePicker');
  if(!picker)return;
  picker.value=current;
  picker.addEventListener('change',()=>{
   if(!valid.includes(picker.value))return;
   current=picker.value;root.dataset.theme=current;
   try{localStorage.setItem(key,current)}catch{}
   window.dispatchEvent(new Event('resize')); // redraw responsive canvas illustrations
  });
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',connect);else connect();
})();
