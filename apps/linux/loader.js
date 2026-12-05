// Charge un .tar (flux d'octets) dans le système de fichiers 9p de v86
async function tarTo9p(emu, reader, onProgress){
  const fs=emu.fs9p;let buf=new Uint8Array(0),got=0;
  const td=new TextDecoder();
  const str=(b,o,n)=>{let e=o;while(e<o+n&&b[e])e++;return td.decode(b.subarray(o,e));};
  const oct=(b,o,n)=>parseInt(str(b,o,n).trim()||'0',8);
  function ensureDir(path){let id=0,cur='';for(const part of path.split('/').filter(Boolean)){cur+='/'+part;const r=fs.SearchPath(cur);id=r.id!==-1?r.id:fs.CreateDirectory(part,id);}return id;}
  async function need(n){if(buf.length>=n)return true;const parts=[buf];let len=buf.length;
    while(len<n){const {done,value}=await reader.read();if(done)break;const c=value.slice();parts.push(c);len+=c.length;got+=c.length;onProgress&&onProgress(got);}
    const nb=new Uint8Array(len);let o=0;for(const p of parts){nb.set(p,o);o+=p.length;}buf=nb;return len>=n;}
  let k=0;const pause=()=>new Promise(r=>setTimeout(r,0));
  for(;;){
    if(++k%25===0)await pause();
    if(!await need(512))break;const h=buf.subarray(0,512);
    if(h.every(x=>x===0))break;
    let name=str(h,0,100);const pre=str(h,345,155);if(pre)name=pre+'/'+name;name=name.replace(/^\.\//,'').replace(/\/$/,'');
    const mode=oct(h,100,8),size=oct(h,124,12),type=String.fromCharCode(h[156]||48),link=str(h,157,100);
    const padded=Math.ceil(size/512)*512;await need(512+padded);
    const data=buf.slice(512,512+size);buf=buf.slice(512+padded);
    if(size>262144)await pause();
    if(!name)continue;const i=name.lastIndexOf('/');const dn=i<0?'':name.slice(0,i),bn=name.slice(i+1);
    if(type==='5'){const id=ensureDir(name);fs.inodes[id].mode=0x4000|mode;}
    else if(type==='2'){const p=ensureDir(dn);if(fs.SearchPath('/'+name).id===-1)fs.CreateSymlink(bn,p,link);}
    else if(type==='0'||type==='\0'){const p=ensureDir(dn);const id=await fs.CreateBinaryFile(bn,p,data);fs.inodes[id].mode=0x8000|mode;}
  }
  await fs.CreateBinaryFile('.pret',0,new Uint8Array(0));
}
if(typeof module!=='undefined')module.exports={tarTo9p};
