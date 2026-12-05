/* 가짜 Firebase: 설명서 화면을 찍기 위해 메모리 안에서만 동작 */
(function(){
  var ST=window.__store||(window.__store={});
  var listeners=[];
  function col(n){return ST[n]||(ST[n]={});}
  function clone(o){return o==null?o:JSON.parse(JSON.stringify(o));}
  function docSnap(id,d){return {id:id,exists:d!=null,data:function(){return clone(d);},metadata:{fromCache:false,hasPendingWrites:false}};}
  function match(d,ws){return ws.every(function(w){var v=d[w[0]];if(w[1]==='==')return v===w[2];if(w[1]==='>')return v>w[2];if(w[1]==='<')return v<w[2];if(w[1]==='>=')return v>=w[2];if(w[1]==='<=')return v<=w[2];return true;});}
  function qSnap(n,ws){var c=col(n),docs=Object.keys(c).filter(function(k){return match(c[k],ws);}).map(function(k){return docSnap(k,c[k]);});
    return {docs:docs,size:docs.length,empty:!docs.length,metadata:{fromCache:false,hasPendingWrites:false},docChanges:function(){return docs.map(function(d){return {type:'added',doc:d};});},forEach:function(f){docs.forEach(f);}};}
  function notify(){setTimeout(function(){listeners.slice().forEach(function(l){try{l();}catch(e){console.error(e);}});},0);}
  function inc(v){return {__inc:v};}
  function applyVals(old,val,merge){var o=merge&&old?clone(old):{};
    (function put(t,s,prev){Object.keys(s).forEach(function(k){var v=s[k];
      if(v&&typeof v==='object'&&'__inc' in v){t[k]=(Number(prev&&prev[k])||0)+v.__inc;}
      else if(merge&&v&&typeof v==='object'&&!Array.isArray(v)){t[k]=t[k]&&typeof t[k]==='object'?t[k]:{};put(t[k],v,prev&&prev[k]);}
      else t[k]=clone(v);});})(o,val,old);return o;}
  function docRef(path){var p=path.split('/'),n=p[0],id=p[1];return {id:id,
    get:function(){return Promise.resolve(docSnap(id,col(n)[id]));},
    set:function(v,opt){col(n)[id]=applyVals(col(n)[id],v,opt&&opt.merge);notify();return Promise.resolve();},
    update:function(v){col(n)[id]=applyVals(col(n)[id],v,true);notify();return Promise.resolve();},
    delete:function(){delete col(n)[id];notify();return Promise.resolve();},
    onSnapshot:function(cb){var l=function(){cb(docSnap(id,col(n)[id]));};listeners.push(l);setTimeout(l,0);return function(){listeners=listeners.filter(function(x){return x!==l;});};}};}
  var seq=0;
  function query(n,ws){return {
    where:function(f,o,v){return query(n,ws.concat([[f,o,v]]));},
    orderBy:function(){return query(n,ws);},limit:function(){return query(n,ws);},
    get:function(){return Promise.resolve(qSnap(n,ws));},
    onSnapshot:function(cb){var l=function(){cb(qSnap(n,ws));};listeners.push(l);setTimeout(l,0);return function(){listeners=listeners.filter(function(x){return x!==l;});};},
    add:function(v){var id='a'+Date.now()+'_'+(seq++);col(n)[id]=applyVals(null,v);notify();return Promise.resolve({id:id});},
    doc:function(id){return docRef(n+'/'+(id||('a'+(seq++))));}};}
  var db={collection:function(n){return query(n,[]);},doc:function(p){return docRef(p);},enablePersistence:function(){return Promise.resolve();},
    batch:function(){var ops=[];return {set:function(r,v,o){ops.push(function(){return r.set(v,o);});},update:function(r,v){ops.push(function(){return r.update(v);});},delete:function(r){ops.push(function(){return r.delete();});},commit:function(){return Promise.all(ops.map(function(f){return f();}));}};}};
  var fs=function(){return db;};fs.FieldValue={increment:inc,serverTimestamp:function(){return Date.now();}};
  var user={uid:'u1',email:window.__EMAIL||'ma.nogi40@gmail.com'};
  window.firebase={initializeApp:function(){},firestore:fs,
    auth:function(){return {onAuthStateChanged:function(cb){setTimeout(function(){cb(user);},0);},signInWithEmailAndPassword:function(){return Promise.resolve();},signOut:function(){}};}};
})();
