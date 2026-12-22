const box=document.querySelector('dialog');
document.querySelectorAll('.zoom').forEach(i=>i.onclick=()=>{box.firstElementChild.src=i.src;box.showModal()});
box.onclick=()=>box.close();
document.querySelectorAll('[data-share]').forEach(b=>b.onclick=async()=>{
  const url=b.dataset.share;
  if(navigator.share) return navigator.share({title:document.title,url}).catch(()=>{});
  try{await navigator.clipboard.writeText(url);b.textContent='اتنسخ الرابط'}catch{b.textContent=url}
});
