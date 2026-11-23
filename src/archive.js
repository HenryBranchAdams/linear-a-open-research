// A shared compressed pool serves individual files and a standard streaming ZIP.
// No research text is loaded into memory merely to render the hub or search.
const archiveByPath = new Map(ARCHIVE_ENTRIES.map(entry=>[entry.name,entry]));
const publicTextCache = new Map();
let publicTextBytes = 0;
const decodeArchive = index => Uint8Array.from(atob(ARCHIVE_POOL[index]),c=>c.charCodeAt(0));
function archiveFileStream(path) {
 const entry=archiveByPath.get(path);
 if(!entry)return null;
 return new Blob([decodeArchive(entry.pool)]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
}
async function readPublicText(path) {
 if(!Object.hasOwn(FILES,path))return null;
 if(publicTextCache.has(path))return publicTextCache.get(path);
 const stream=archiveFileStream(path);if(!stream)return null;
 const text=await new Response(stream).text();
 if(text.length<400000){
  while(publicTextBytes+text.length>1200000&&publicTextCache.size){const first=publicTextCache.keys().next().value;publicTextBytes-=publicTextCache.get(first).length;publicTextCache.delete(first);}
  publicTextCache.set(path,text);publicTextBytes+=text.length;
 }
 return text;
}
function searchPublicFiles(query) {
 const terms=[...new Set(query.toLowerCase().match(/[\p{L}\p{N}_*-]{2,80}/gu)||[])];
 if(!terms.length)return new Set(FILE_PATHS.filter(p=>p.toLowerCase().includes(query.toLowerCase())));
 let matches=null;
 for(const term of terms){
  let ids=Object.hasOwn(FILE_SEARCH,term)?FILE_SEARCH[term]:null;
  if(!ids&&term.length>=3){ids=[];for(const token of Object.keys(FILE_SEARCH))if(token.startsWith(term))ids.push(...FILE_SEARCH[token]);}
  const set=new Set(ids||[]);matches=matches===null?set:new Set([...matches].filter(id=>set.has(id)));
  if(!matches.size)break;
 }
 return new Set([...matches].map(id=>FILE_PATHS[id]));
}
function archiveZipStream() {
 const encoder=new TextEncoder(),central=[];
 let index=0,offset=0,centralSize=0,ended=false;
 return new ReadableStream({pull(controller){
  if(index<ARCHIVE_ENTRIES.length){
   const item=ARCHIVE_ENTRIES[index++],name=encoder.encode(item.name),data=decodeArchive(item.pool),header=new Uint8Array(30+name.length),v=new DataView(header.buffer);
   v.setUint32(0,0x04034b50,true);v.setUint16(4,20,true);v.setUint16(6,0x800,true);v.setUint16(8,8,true);v.setUint16(10,item.time,true);v.setUint16(12,item.date,true);v.setUint32(14,item.crc,true);v.setUint32(18,data.length,true);v.setUint32(22,item.size,true);v.setUint16(26,name.length,true);header.set(name,30);
   const dir=new Uint8Array(46+name.length),d=new DataView(dir.buffer);
   d.setUint32(0,0x02014b50,true);d.setUint16(4,20,true);d.setUint16(6,20,true);d.setUint16(8,0x800,true);d.setUint16(10,8,true);d.setUint16(12,item.time,true);d.setUint16(14,item.date,true);d.setUint32(16,item.crc,true);d.setUint32(20,data.length,true);d.setUint32(24,item.size,true);d.setUint16(28,name.length,true);d.setUint32(42,offset,true);dir.set(name,46);
   central.push(dir);centralSize+=dir.length;offset+=header.length+data.length;controller.enqueue(header);controller.enqueue(data);return;
  }
  if(!ended){ended=true;for(const dir of central)controller.enqueue(dir);const end=new Uint8Array(22),e=new DataView(end.buffer);e.setUint32(0,0x06054b50,true);e.setUint16(8,ARCHIVE_ENTRIES.length,true);e.setUint16(10,ARCHIVE_ENTRIES.length,true);e.setUint32(12,centralSize,true);e.setUint32(16,offset,true);controller.enqueue(end);controller.close();central.length=0;}
 },cancel(){central.length=0;}});
}
