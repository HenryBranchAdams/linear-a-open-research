import fs from 'node:fs';
import path from 'node:path';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {deflateRawSync} from 'node:zlib';
const read=p=>fs.readFileSync(p,'utf8');
const missions=JSON.parse(read('content/missions.json')),findings=JSON.parse(read('content/findings.json')),imageCredits=JSON.parse(read('content/image-credits.json')),journal=JSON.parse(read('content/journal.json')),hub=JSON.parse(read('content/hub.json'));
const files={};
function walk(dir){for(const e of fs.readdirSync(dir,{withFileTypes:true})){const p=path.join(dir,e.name);if(e.isDirectory())walk(p);else if(/\.(md|json|jsonl|py|csv|tsv|txt|js|ts|mjs|sql|sh|html|cpp)$/.test(p)||/^LICENSE(?:[-.]|$)/.test(e.name))files[p]=read(p);}}
for(const p of ['research','analysis','missions','release'])walk(p);
for(const p of ['README.md','CURRENT_STATE.md','START_HERE.md','CONTRIBUTING.md','CONTRIBUTION_TEMPLATE.md','AGENTS.md','DESIGN.md','LICENSES.md','LICENSE','LICENSE-KAMI','LICENSE-JetBrainsMono.txt','design-qa.md','PUBLICATION.md'])files[p]=read(p);
const filePaths=Object.keys(files).sort(),meta={},search={};
for(const [index,p] of filePaths.entries()){
 const text=files[p],h=/^#\s+(.+)$/m.exec(text);
 meta[p]={title:(h?h[1].replace(/[*`]/g,''):p.split('/').pop()).slice(0,180),bytes:Buffer.byteLength(text)};
 for(const term of new Set((p+'\n'+text).toLowerCase().match(/[\p{L}\p{N}_*-]{2,80}/gu)||[])){
  (search[term]??=[]).push(index);
 }
}
fs.rmSync('dist',{recursive:true,force:true});fs.mkdirSync('dist/server',{recursive:true});fs.mkdirSync('dist/.openai',{recursive:true});fs.copyFileSync('.openai/hosting.json','dist/.openai/hosting.json');
if(fs.existsSync('drizzle'))fs.cpSync('drizzle','dist/drizzle',{recursive:true});
execFileSync('python3',['scripts/package-release.py']);
// The release remains a normal, independently inspectable ZIP. The Worker uses
// the same members through one compressed pool, avoiding a second embedded ZIP.
const zipEntries=JSON.parse(execFileSync('python3',['-c',`import zipfile,json
z=zipfile.ZipFile('dist/release.zip')
print(json.dumps([{'name':i.filename,'crc':i.CRC,'size':i.file_size,'date':((i.date_time[0]-1980)<<9)|(i.date_time[1]<<5)|i.date_time[2],'time':(i.date_time[3]<<11)|(i.date_time[4]<<5)|(i.date_time[5]//2)} for i in z.infolist()]))`],{encoding:'utf8',maxBuffer:4*1024*1024}));
const pool=[],poolHashes=new Map();
for(const entry of zipEntries){
 const bytes=fs.readFileSync(entry.name),hash=createHash('sha256').update(bytes).digest('hex');
 let slot=poolHashes.get(hash);
 if(slot===undefined){slot=pool.length;poolHashes.set(hash,slot);pool.push(deflateRawSync(bytes,{level:9}).toString('base64'));}
 entry.pool=slot;
}
const entryNames=new Set(zipEntries.map(x=>x.name));
for(const p of filePaths)if(!entryNames.has(p))throw new Error('Indexed file missing from release: '+p);
const packets={};for(const m of missions)packets[m.id]=fs.readFileSync(`dist/packets/${m.id}.zip`).toString('base64');
const assets={};for(const name of fs.readdirSync('public/assets').sort()){
 const type={'.jpg':'image/jpeg','.woff2':'font/woff2'}[path.extname(name)];
 if(type)assets[name]={path:'public/assets/'+name,type};
}
hub.counts.files=filePaths.length;
const style=read('src/kami.css')+'\n'+read('src/research.css')+'\n'+read('src/hub.css'),client=read('src/client.js');
const constants=`const HUB=${JSON.stringify(hub)};\nconst DATA=${JSON.stringify({missions,findings,packets,imageCredits,journal})};\nconst FILE_PATHS=${JSON.stringify(filePaths)};\nconst FILE_META=${JSON.stringify(meta)};\nconst FILE_SEARCH=${JSON.stringify(search)};\nconst FILES=Object.fromEntries(FILE_PATHS.map(path=>[path,'']));\nconst ARCHIVE_POOL=${JSON.stringify(pool)};\nconst ARCHIVE_ENTRIES=${JSON.stringify(zipEntries)};\nconst ASSETS=${JSON.stringify(assets)};\nconst STYLE=${JSON.stringify(style)};\nconst CLIENT=${JSON.stringify(client)};\n`;
const db=read('src/db.js').replaceAll('export ',''),worker=read('src/worker.js').replace(/^import .*\n/,'');
const contributionData=read('src/contribution-data.js').replace(/^export /gm,'');
fs.writeFileSync('dist/server/index.js',constants+read('src/archive.js')+'\n'+db+'\n'+contributionData+'\n'+read('src/editorial.js')+'\n'+read('src/contribution-ui.js')+'\n'+read('src/journal-ui.js')+'\n'+read('src/hub.js')+'\n'+worker);
console.log(`Built Worker with ${filePaths.length} indexed files and ${pool.length} unique compressed members. Raw downloads and full release preserve original bytes.`);
