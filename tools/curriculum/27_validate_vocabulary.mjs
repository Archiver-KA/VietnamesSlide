// Offline authoring validation; no runtime DB or network writes.
import { readFileSync } from "node:fs";
import { resolve } from 'node:path';
import { reviewQueue } from './27_review_queue.mjs';
import { sourcesDir } from '../workspace/paths.mjs';
function parseCSV(input) {
  const text=input.replace(/^\uFEFF/,"");let rows=[],row=[],field="",quoted=false,closed=false;
  for(let i=0;i<text.length;i++){
    let c=text[i];
    if(quoted){if(c==='"'){if(text[i+1]==='"'){field+='"';i++}else{quoted=false;closed=true}}else field+=c;continue}
    if(closed&&c!==","&&c!=="\n"&&c!=="\r")throw Error("Unexpected character after closing quote");
    if(c==='"'){if(field.length||closed)throw Error("Unexpected opening quote");quoted=true;continue}
    if(c===","){row.push(field);field="";closed=false;continue}
    if(c==="\n"||c==="\r"){if(c==="\r"&&text[i+1]==="\n")i++;row.push(field);rows.push(row);row=[];field="";closed=false;continue}
    field+=c
  }
  if(quoted)throw Error("Unclosed quoted field");
  if(field.length||row.length||closed){row.push(field);rows.push(row)}
  const head=rows.shift();if(!head||new Set(head).size!==head.length)throw Error("Invalid CSV header");
  if(rows.some(r=>r.length!==head.length))throw Error("CSV column mismatch");
  return rows.map(r=>Object.fromEntries(head.map((k,i)=>[k,r[i]])));
}
// Southern reference draft: HCMC-oriented broad mapping from Vietnamese orthography.
function southern(s) {
  const plain=s.toLowerCase().normalize("NFD").replace(/[\u0300\u0301\u0309\u0303\u0323]/g,"").normalize("NFC");
  const ons={ngh:"ŋ",ng:"ŋ",gh:"ɣ",gi:"j",qu:"w",kh:"x",ph:"f",th:"tʰ",tr:"ʈ",ch:"c",nh:"ɲ",b:"ɓ",c:"k",d:"j",đ:"ɗ",g:"ɣ",h:"h",k:"k",l:"l",m:"m",n:"n",p:"p",r:"ɣ",s:"ʂ",t:"t",v:"j",x:"s"};
  const rimes={a:"aː",ă:"ă",â:"ɤ̆",e:"ɛ",ê:"e",i:"i",y:"i",o:"ɔ",ô:"o",ơ:"ɤ",u:"u",ư:"ɯ",ia:"iə",iê:"iə",ya:"iə",yê:"iə",ua:"uə",uô:"uə",ưa:"ɯə",ươ:"ɯə",oa:"waː",oă:"wă",oe:"wɛ",oo:"ɔː",uâ:"wɤ̆",uă:"wă",uê:"we",uy:"wi",uya:"wiə",uyê:"wiə",uơ:"wɤ",ue:"wɛ",ai:"aːj",ay:"ăj",au:"ăw",ao:"aːw",eo:"ɛw",êu:"ew",iu:"iw",ui:"uj",uôi:"uəj",ươi:"ɯəj",ươu:"ɯəw",ưu:"ɯw",iêu:"iəw",yêu:"iəw",ơi:"ɤj",oi:"ɔj",ôi:"oj",âu:"ɤ̆w",ây:"ɤ̆j",uây:"wɤ̆j",uai:"waːj",uay:"wăj",oai:"waːj",oay:"wăj",oao:"waːw",oeo:"wɛw","ưi":"ɯj"};
  const key=Object.keys(ons).sort((a,b)=>b.length-a.length).find(k=>plain.startsWith(k));
  let onset=key?ons[key]:"",rest=key?plain.slice(key.length):plain;
  if(key==="gi"){if(!rest)rest="i";else if(rest.startsWith("ê"))rest="i"+rest}
  if(key==="qu"&&!rest)rest="u";
  if(rimes[rest])return onset+rimes[rest];
  const coda=["ng","nh","ch","c","n","m","p","t"].find(k=>rest.endsWith(k));
  if(!coda)return null;
  const nuc=rest.slice(0,-coda.length);
  if(!rimes[nuc])return null;
  const vowel=rimes[nuc], glide=vowel.startsWith("w")?"w":"", mono=glide?vowel.slice(1):vowel;
  const nasal=["ng","nh","n"].includes(coda), stop=["ch","c","t"].includes(coda);
  if(!nasal&&!stop)return onset+vowel+coda;
  let final;
  if(["nh","ch"].includes(coda)){
    const v={"aː":"ă","e":"ɤ","i":"ɪ"}[mono];
    if(!v)return null;
    final=glide+v+(nasal?"n":"t");
  }else if(["n","t"].includes(coda)&&["i","e"].includes(mono)){
    final=glide+(mono==="i"?"ɪ":"e")+(nasal?"n":"t");
  }else if(["o","ɔ","u"].includes(mono)){
    let v=mono;
    if(["ng","c"].includes(coda))v=mono==="u"?"ʊw":"ăw";
    else if(mono==="u"||mono==="o")v+="ː";
    final=glide+v+(nasal?"ŋ͡m":"k͡p");
  }else final=vowel+(nasal?"ŋ":"k");
  return onset+final;
}
function validate(catalog,master,matrix,syllabus,opts={}) {
  const errors=[],nodes=new Map(master.map(r=>[r.node_id,r])),mat=new Map(matrix.map(r=>[r.node_id,r])),counts={},sessionCounts={},ids=new Map(),keys=new Set(),surfaces=new Map(),plans=new Map(),checks={};
  const fail=(s)=>errors.push(s);
  const norm=(s)=>s.normalize("NFC").trim().toLowerCase().replace(/\s+/g," ");
  const orthTone=(s)=>{const m=s.normalize("NFD").match(/[\u0300\u0301\u0309\u0303\u0323]/g)||[];return m.length>1?"INVALID":({"̀":"HUYEN","́":"SAC","̉":"HOI","̃":"NGA","̣":"NANG"}[m[0]]??"NGANG")};
  let node="";
  for(const line of syllabus.split(/\r?\n/)){
    let h=line.match(/^- \*\*ID:\*\* `(node_[^`]+)`/);if(h)node=h[1];
    let p=line.match(/^\| (P\d{3}) \|.*\| (\d+) \|$/);if(p){let k=node+"/"+p[1];if(plans.has(k))fail("duplicate plan "+k);plans.set(k,Number(p[2]))}
  }
  if(master.length!==51||nodes.size!==51||matrix.length!==51||mat.size!==51)fail("Approved curriculum must contain exactly 51 master and matrix rows");
  if(master.reduce((s,r)=>s+Number(r.vocab_target_count),0)!==4591)fail("Approved curriculum vocabulary target mismatch");
  for(const n of master){let m=mat.get(n.node_id);if(!m||Number(m.vocab_count)!==Number(n.vocab_target_count))fail("Master/matrix mismatch "+n.node_id);const ps=[...plans.entries()].filter(([k])=>k.startsWith(n.node_id+"/"));if(ps.length!==Number(m?.session_count)||ps.reduce((s,[,v])=>s+v,0)!==Number(n.vocab_target_count))fail("Syllabus plan mismatch "+n.node_id)}
  const required=["vocab_id","introduced_in_node_id","cefr_level","session_plan_id","word_vi","sense_key","tone_pattern","ipa_segmental","ipa_tonal_draft","ipa_southern_segmental","ipa_southern_tonal_draft","ipa_southern_status","ipa_status","audio_status","review_status","reference_dialect"];
  for(const r of catalog){
    const id=r.vocab_id,label=id||"(missing ID)";
    for(const k of required)if(typeof r[k]!=="string"||!r[k].trim())fail(label+" missing "+k);
    if(!/^voc_[a-z0-9_]+$/.test(id))fail(label+" invalid ID");
    if(ids.has(id))fail(label+" duplicate ID");ids.set(id,r);
    if(!r.word_vi||r.word_vi!==r.word_vi.normalize("NFC")||r.word_vi!==r.word_vi.trim().replace(/\s+/g," "))fail(label+" word_vi must be canonical NFC and whitespace-normalized");
    const k=norm(r.word_vi)+"|"+r.sense_key;if(keys.has(k))fail(label+" duplicate surface+sense");keys.add(k);
    if(!/^[a-z0-9_]+$/.test(r.sense_key))fail(label+" invalid sense_key");
    (surfaces.get(norm(r.word_vi))??surfaces.set(norm(r.word_vi),[]).get(norm(r.word_vi))).push(r);
    let n=nodes.get(r.introduced_in_node_id);if(!n||r.cefr_level!==n.cefr_level)fail(label+" invalid node/CEFR");
    if(n?.arc_id==="arc_milestone")fail(label+" milestone cannot introduce vocabulary");
    counts[r.introduced_in_node_id]=(counts[r.introduced_in_node_id]??0)+1;
    if(!r.session_plan_id.startsWith(r.introduced_in_node_id+"/")||!plans.has(r.session_plan_id))fail(label+" invalid session plan");
    sessionCounts[r.session_plan_id]=(sessionCounts[r.session_plan_id]??0)+1;
    if(r.tone_pattern!==r.word_vi.split(/[\s-]+/).map(orthTone).join("-")||r.tone_pattern.includes("INVALID"))fail(label+" tone mismatch");
    const syllables=r.word_vi.split(/[\s-]+/);
    for(const field of ["ipa_segmental","ipa_tonal_draft","ipa_southern_segmental","ipa_southern_tonal_draft"]){const p=r[field];if(!/^\/[^/]+\/$/u.test(p)||p.slice(1,-1).split(" ").length!==syllables.length)fail(label+" invalid "+field)}
    const toneMarks={NGANG:"˧",HUYEN:"˧˩",SAC:"˧˥",HOI:"˨˩˦",NGA:"˧ˀ˥",NANG:"˨˩ʔ"};
    const tonalParts=r.ipa_tonal_draft.slice(1,-1).split(" "),segmentalParts=r.ipa_segmental.slice(1,-1).split(" ");
    for(let i=0;i<syllables.length;i++){const tone=orthTone(syllables[i]),plain=syllables[i].toLowerCase().normalize("NFD").replace(/[\u0300\u0301\u0309\u0303\u0323]/g,"").normalize("NFC"),checked=/(ch|[cpt])$/.test(plain);if(checked&&!["SAC","NANG"].includes(tone))fail(label+" invalid checked syllable tone");const mark=checked&&tone==="SAC"?"˦˥":checked&&tone==="NANG"?"˨˩":toneMarks[tone];if(tonalParts[i]!==segmentalParts[i]+mark)fail(label+" tonal IPA mismatch")}
    // Hanoi reference: nh/ch are pre-velar realizations of ŋ/k; keep the fronting
    // diacritic and conditioning vowel in the pronunciation-oriented broad draft.
    for(let i=0;i<syllables.length;i++){
      const plain=syllables[i].toLowerCase().normalize("NFD").replace(/[\u0300\u0301\u0309\u0303\u0323]/g,"").normalize("NFC");
      const match=plain.match(/([aêiy])(nh|ch)$/);
      const segment=segmentalParts[i]??"";
      if(match){const vowel={a:"ɛ",ê:"e",i:"i",y:"i"}[match[1]],coda=match[2]==="nh"?"ŋ̟":"k̟";if(!segment.endsWith(vowel+coda))fail(label+" northern fronted velar draft mismatch")}
      else if(/[ɲc]$/u.test(segment))fail(label+" unexpected northern palatal coda");
    }
    const southernToneMarks={NGANG:"˧˧",HUYEN:"˨˩",SAC:"˧˥",HOI:"˦˨˦",NGA:"˦˨˦",NANG:"˨˩˨"};
    const southernSegments=(r.ipa_southern_segmental??"").slice(1,-1).split(" "),southernTonal=(r.ipa_southern_tonal_draft??"").slice(1,-1).split(" ");
    for(let i=0;i<syllables.length;i++){
      const word=syllables[i],tone=orthTone(word),plain=word.toLowerCase().normalize("NFD").replace(/[\u0300\u0301\u0309\u0303\u0323]/g,"").normalize("NFC"),checked=/(ch|[cpt])$/.test(plain);
      const expected=southern(word),mark=checked&&tone==="SAC"?"˦˥":checked&&tone==="NANG"?"˨˩":southernToneMarks[tone];
      if(!expected||southernSegments[i]!==expected)fail(label+" southern segmental draft rule mismatch");
      if(southernTonal[i]!==southernSegments[i]+mark)fail(label+" southern tonal IPA mismatch");
    }
    if(!["DRAFT_UNVERIFIED","VERIFIED"].includes(r.ipa_southern_status))fail(label+" invalid southern IPA status");
    if(typeof r.ipa_southern_full!=="string")fail(label+" missing southern full IPA field");
    if(r.ipa_southern_status==="DRAFT_UNVERIFIED"&&r.ipa_southern_full)fail(label+" southern draft cannot populate verified field");
    if(r.ipa_southern_status==="VERIFIED"&&!r.ipa_southern_full?.trim())fail(label+" verified southern IPA missing");
    const meaningFields=["entry_type","meaning_vi","meaning_en","meaning_ja","meaning_ko","meaning_zh","example_vi"];
    if(r.sense_key==="pending"){if(meaningFields.some(k=>r[k])||r.review_status!=="DRAFT_UNREVIEWED")fail(label+" pending lexical record must not claim reviewed content");if(opts.publishReady)fail(label+" pending sense cannot publish")}else{
    for(const k of meaningFields)if(!r[k]?.trim())fail(label+" missing "+k);
    if(!norm(r.example_vi).includes(norm(r.word_vi)))fail(label+" example must include the target surface");
    if(!/[\u3040-\u30ff\u3400-\u9fff]/u.test(r.meaning_ja)||!/[가-힣]/u.test(r.meaning_ko)||!/[\u3400-\u9fff]/u.test(r.meaning_zh))fail(label+" missing expected language script");
    if(!["noun","verb","adjective","adverb","particle","pronoun","numeral","determiner","classifier","expression","verb_phrase","adjective_phrase","fixed_phrase","other"].includes(r.entry_type))fail(label+" invalid entry type");
    }
    if(!["DRAFT_UNVERIFIED","VERIFIED"].includes(r.ipa_status))fail(label+" invalid IPA status");
    if(!["DEFERRED","MISSING","VERIFIED"].includes(r.audio_status))fail(label+" invalid audio status");
    if(!["DRAFT_UNREVIEWED","REVIEWED"].includes(r.review_status))fail(label+" invalid review status");
    if(!["NORTHERN","SOUTHERN"].includes(r.reference_dialect))fail(label+" invalid reference dialect");
    if(r.ipa_status==="DRAFT_UNVERIFIED"&&r.ipa_full)fail(label+" draft IPA cannot populate verified field");
    if(r.ipa_status==="VERIFIED"&&!r.ipa_full.trim())fail(label+" verified IPA missing");
    if(["DEFERRED","MISSING"].includes(r.audio_status)&&r.audio_url)fail(label+" missing audio cannot have a fake URL");
    if(r.audio_status==="VERIFIED"&&!/^https:\/\/\S+$/.test(r.audio_url))fail(label+" verified audio URL missing/invalid");
    if(r.review_status==="REVIEWED"&&!r.review_reference.trim())fail(label+" reviewed content needs review reference");
    if(opts.publishReady&&(r.ipa_southern_status!=="VERIFIED"||r.ipa_status!=="VERIFIED"||r.audio_status!=="VERIFIED"||r.review_status!=="REVIEWED"))fail(label+" not publish-ready");
  }
  for(const [name,list] of surfaces){if(list.length>1&&list.some(r=>r.sense_key==="pending"||!r.usage_note.trim()))fail("Homograph needs explicit reviewed sense distinction: "+name)}
  for(const r of catalog)if(r.variant_of){let p=r.variant_of,seen=new Set([r.vocab_id]);while(p){if(seen.has(p)||!ids.has(p)){fail(r.vocab_id+" invalid/cyclic variant_of");break}seen.add(p);p=ids.get(p).variant_of}}
  for(const [n,c] of Object.entries(counts))if(c>Number(nodes.get(n)?.vocab_target_count))fail("node quota exceeded "+n);
  for(const [p,c] of Object.entries(sessionCounts))if(c>plans.get(p))fail("session quota exceeded "+p);
  if(opts.complete||opts.publishReady){for(const n of master)if((counts[n.node_id]??0)!==Number(n.vocab_target_count))fail("incomplete node "+n.node_id);for(const [p,v] of plans)if((sessionCounts[p]??0)!==v)fail("incomplete session "+p)}
  const progress=master.map(n=>({node_id:n.node_id,cefr_level:n.cefr_level,target:Number(n.vocab_target_count),authored:counts[n.node_id]??0,remaining:Number(n.vocab_target_count)-(counts[n.node_id]??0)}));
  const result={ok:errors.length===0,errors,summary:{target:master.reduce((s,r)=>s+Number(r.vocab_target_count),0),authored:catalog.length,remaining:master.reduce((s,r)=>s+Number(r.vocab_target_count),0)-catalog.length,completeLexicalNodes:progress.filter(r=>r.target>0&&r.authored===r.target).length,authoredSessions:Object.keys(sessionCounts).length,linguisticallyReviewed:catalog.filter(r=>r.review_status==="REVIEWED").length,verifiedIPA:catalog.filter(r=>r.ipa_status==="VERIFIED").length,southernDrafts:catalog.filter(r=>r.ipa_southern_tonal_draft).length,verifiedSouthernIPA:catalog.filter(r=>r.ipa_southern_status==="VERIFIED").length,verifiedAudio:catalog.filter(r=>r.audio_status==="VERIFIED").length,tonalDrafts:catalog.filter(r=>r.ipa_tonal_draft).length,pendingSenses:catalog.filter(r=>r.sense_key==="pending").length,deferredAudio:catalog.filter(r=>r.audio_status==="DEFERRED").length},progress};return result
}
const read = (name) => readFileSync(resolve(sourcesDir, name), "utf8");
const flags = process.argv.slice(2);
if (flags.some(f => !["--complete","--publish-ready","--review-queue"].includes(f))) throw Error("Unknown option");
const queue = flags.includes("--review-queue");
if (queue && flags.length !== 1) throw Error("Use --review-queue by itself");
const catalog = parseCSV(read("27_vocabulary_catalog.csv"));
const master = parseCSV(read("07_Master_Curriculum_Nodes_A1_to_C2.csv"));
const result = validate(catalog,master,parseCSV(read("04_MVP_Content_and_Asset_Matrix.csv")), read("13b_curriculum_syllabus_full.md"), {complete:queue||flags.includes("--complete"),publishReady:flags.includes("--publish-ready")});
if (queue && result.ok) {
  // Stable within each group. The master owns phase and access, never the CEFR level.
  const rank = new Map(master.map(n => {
    if (n.release_phase !== "v1.0") return [n.node_id, 2];
    if (!["FREE", "PRO"].includes(n.access_tier)) throw Error("Unknown access tier");
    return [n.node_id, n.access_tier === "FREE" ? 0 : 1];
  }));
  const ordered = catalog.toSorted((a,b) => rank.get(a.introduced_in_node_id) - rank.get(b.introduced_in_node_id));
  for (const item of reviewQueue(ordered)) console.log(JSON.stringify(item));
} else console.log(JSON.stringify(result, null, 2));
if (!result.ok) process.exitCode = 1;
