/* Web forms that email the company (Request a bid on the Contact page, the home page contact form).
   Any <form data-bid data-key="…" data-to="…">: every named field is sent, labelled by its name, through Web3Forms
   (https://web3forms.com) to the address the key was created for. No key yet, or the service fails: the visitor's
   email app opens with the same request filled in, so a request is never lost. */
(()=>{
const API='https://api.web3forms.com/submit';
document.querySelectorAll('form[data-bid]').forEach(f=>{
  const note=f.querySelector('.bid-note,#note'),btn=f.querySelector('button[type=submit]'),done=f.querySelector('.bid-done'),proj=f.querySelector('[data-proj]');
  const say=(t,ok)=>{if(!note)return;note.textContent=t;note.classList.toggle('ok',!!ok);note.classList.toggle('bad',!ok)};
  // Subcontractors and suppliers are introducing their company: the project questions don't apply
  const sync=()=>{if(!proj)return;const t=f.querySelector('input[type=radio]:checked');proj.hidden=!!t&&/supplier|vendor/i.test(t.value)};
  f.addEventListener('change',e=>{if(e.target.type==='radio')sync()});sync();
  f.addEventListener('submit',async e=>{
    e.preventDefault();
    const label=btn.innerHTML;
    const name=f.querySelector('[name=Name],[name=name]'),email=f.querySelector('[name=Email],[name=email]');
    f.querySelectorAll('[aria-invalid]').forEach(x=>x.removeAttribute('aria-invalid'));
    const miss=[name&&!name.value.trim()&&name,email&&!(email.value.trim()&&email.validity.valid)&&email].filter(Boolean);
    if(miss.length){miss.forEach(x=>x.setAttribute('aria-invalid','true'));miss[0].focus();say('Please add your name and a valid email so we can reply.');return}
    // collect answers (hidden sections and empty fields are left out; checkboxes are joined)
    const data={};
    f.querySelectorAll('input,select,textarea').forEach(x=>{
      if(!x.name||x.name==='website'||x.closest('[hidden]'))return;
      if((x.type==='radio'||x.type==='checkbox')&&!x.checked)return;
      const v=String(x.value||'').trim();if(!v)return;
      data[x.name]=data[x.name]?data[x.name]+', '+v:v;
    });
    const hp=f.querySelector('[name=website]');
    const type=data['Request type']||data.t||'Request',who=data.Name||data.name||'',co=data.Company||data.company||'',pj=data.Project||'';
    const subject=[type+' request',pj,co||who].filter(Boolean).join(' – ');
    data['Sent from']=location.href.split('#')[0];
    const to=f.dataset.to||'info@nscltd.ca';
    const fallback=()=>{
      const body=Object.entries(data).map(([k,v])=>k+': '+v).join('\n');
      location.href='mailto:'+to+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
      say('Your email app should open with the request filled in. If it does not, email '+to+'.',true);
    };
    if(hp&&hp.value){finish();return} // a bot filled the hidden field: pretend it worked
    if(!f.dataset.key){fallback();return}
    btn.disabled=true;btn.textContent='Sending…';say('');
    try{
      // the service uses the field called "email" as the reply-to address, so the visitor's email goes in once, under that name
      const send=Object.assign({},data);const em=send.Email||send.email;delete send.Email;delete send.email;send.email=em;
      const r=await fetch(API,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
        body:JSON.stringify(Object.assign({access_key:f.dataset.key,subject,from_name:'NSC website'},send))});
      const j=await r.json().catch(()=>({}));
      if(!r.ok||!j.success)throw new Error(j.message||r.status);
      finish();
    }catch(err){
      btn.disabled=false;btn.innerHTML=label;
      say('The form could not send just now. Your email app will open with the request instead.');
      setTimeout(fallback,1200);
    }
    function finish(){
      if(done){[...f.children].forEach(c=>{if(c!==done)c.hidden=true});done.hidden=false;done.focus();f.scrollIntoView({behavior:'smooth',block:'center'})}
      else{f.reset();sync();btn.disabled=false;btn.innerHTML=label;say('Thank you. Your request was sent; we reply within one business day.',true)}
    }
  });
});
})();
