import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { launchChromium } from './playwright_runtime.mjs';

const ROOT=process.cwd();
const MATERIALS=path.resolve(ROOT,'..','materials_purchased');
const TMP=path.join(ROOT,'tmp_s4b');
const OUT=path.join(ROOT,'out');
const DIST=path.join(ROOT,'dist');
const COMIC_OUT=path.join(DIST,'s4b','comics');
const EXAM_TMP=path.join(TMP,'exams');
const PRACTICE_TMP=path.join(TMP,'extract');
const COMIC_TEXT=path.join(TMP,'comic_text');
let buildWordsCache={pageWords:{}};
for(const dir of [TMP,OUT,COMIC_OUT,EXAM_TMP,PRACTICE_TMP,COMIC_TEXT])fs.mkdirSync(dir,{recursive:true});
const nfkc=(v)=>String(v??'').normalize('NFKC');
const clean=(v)=>nfkc(v).replace(/\s+/g,' ').trim();
const normWord=(v)=>clean(v).toLowerCase().replace(/[’']/g,"'").replace(/[^a-z0-9']+/g,' ').trim();
const jsonRead=(file)=>JSON.parse(fs.readFileSync(file,'utf8'));
const writeJson=(file,value)=>fs.writeFileSync(file,`${JSON.stringify(value,null,2)}\n`,'utf8');
const hash=(file)=>crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
const materialFiles=(dir)=>fs.existsSync(dir)?fs.readdirSync(dir).map((name)=>path.join(dir,name)):[];
const findFile=(dir,predicate)=>materialFiles(dir).find((file)=>predicate(path.basename(file),file));

function extractPdfText(pdf,cacheName,layout=false){
  const cache=path.join(EXAM_TMP,cacheName);
  if(!fs.existsSync(cache)||fs.statSync(cache).size<20){try{execFileSync('pdftotext',[layout?'-layout':'-raw','-enc','UTF-8',pdf,cache],{stdio:'ignore'});}catch{}}
  return fs.existsSync(cache)?fs.readFileSync(cache,'utf8'):'';
}
function decodeXml(value){return String(value).replace(/&#(\d+);/g,(_,n)=>String.fromCodePoint(Number(n))).replace(/&#x([0-9a-f]+);/gi,(_,n)=>String.fromCodePoint(parseInt(n,16))).replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&apos;/g,"'");}
function parseWorkbookMapping(){
  const dir=path.join(TMP,'xlsx1','out');
  const out={必考词:new Map(),基础词:new Map(),简单基础词:new Map(),超纲词:new Map()};
  const sharedFile=path.join(dir,'xl','sharedStrings.xml'); if(!fs.existsSync(sharedFile))return out;
  const shared=fs.readFileSync(sharedFile,'utf8');
  const strings=[...shared.matchAll(/<si>([\s\S]*?)<\/si>/g)].map((m)=>decodeXml([...m[1].matchAll(/<t[^>]*>([\s\S]*?)<\/t>/g)].map((x)=>x[1]).join('')));
  ['必考词','基础词','简单基础词','超纲词'].forEach((book,index)=>{const file=path.join(dir,'xl','worksheets',`sheet${index+1}.xml`);if(!fs.existsSync(file))return;for(const cell of fs.readFileSync(file,'utf8').matchAll(/<c\b[^>]*t="s"[^>]*>\s*<v>(\d+)<\/v>\s*<\/c>/g)){const text=strings[Number(cell[1])]||'';const m=text.match(/(?:Unit\s*|超纲词)([A-Za-z0-9-]+)\s*=\s*第\s*(\d+)\s*页/i);if(m)out[book].set(clean(m[1]).replace(/\s+/g,'').toLowerCase(),Number(m[2]));}});
  return out;
}
function workbookPage(mapping,book,unit){if(!unit)return null;const key=clean(unit).replace(/^Unit\s*/i,'').replace(/^超纲词/i,'').replace(/\s+/g,'').toLowerCase();return mapping[book]?.get(key)??null;}

function splitWordRow(row){
  const exampleRe=/\b[A-Z][A-Za-z'’,-]{1,}(?=\s+[a-z][A-Za-z'’,-]{1,}(?:\s|$))/;let started=false;let exampleColumn=0;const posLines=[];const exampleLines=[];
  for(const raw0 of row.lines){const raw=String(raw0??'');if(!started){const m=exampleRe.exec(raw);if(!m){posLines.push(raw);continue;}started=true;exampleColumn=m.index;if(raw.slice(0,m.index).trim())posLines.push(raw.slice(0,m.index));exampleLines.push(raw.slice(m.index));continue;}const ascii=[...raw.matchAll(/[A-Za-z][A-Za-z'’,-]*/g)];const firstChinese=/[\u3400-\u9fff]/.exec(raw);const meaningful=ascii.find((m)=>!/^(?:n|v|adj|adv|prep|art|conj|pron)$/i.test(m[0]));if(firstChinese&&meaningful&&firstChinese.index<meaningful.index)exampleLines.push(raw.slice(meaningful.index));else if(firstChinese&&!meaningful){const gaps=[...raw.matchAll(/(?<=\S)\s{4,}(?=\S)/g)];if(gaps.length)exampleLines.push(raw.slice(gaps[gaps.length-1].index+gaps[gaps.length-1][0].length));else if(firstChinese.index>=exampleColumn)exampleLines.push(raw);}else exampleLines.push(raw);}
  const prefix=posLines.join(' '),example=exampleLines.join(' '),cn=/[\u3400-\u9fff]/.exec(example);return{word:row.word,ipa:row.ipa==='无'?'':row.ipa,pos_cn:clean(prefix).slice(0,260),example_en:clean(cn?example.slice(0,cn.index):example).slice(0,360),example_cn:clean(cn?example.slice(cn.index):'').slice(0,360)};
}
function detectUnit(line,book){const text=clean(line);if(book==='2200核心词'){const m=/^(\d{1,3})\s+考研英语单词/.exec(text);return m?String(Number(m[1])).padStart(2,'0'):null;}if(book==='超纲词'){const m=/^([A-Z](?:-[A-Z])?(?:-\d+)+)\s*(?:\.|$)/i.exec(text);return m?m[1]:null;}if(book==='简单基础词'){const m=/^Unit\s*31\s*-\s*(\d+)\s*-\s*(\d+)/i.exec(text);return m?`Unit31-${Number(m[1])}-${Number(m[2])}`:null;}const m=/^Unit\s*0?(\d+)\s*-\s*(\d+)/i.exec(text);return m?`Unit${Number(m[1])}-${Number(m[2])}`:null;}
function practiceSpecs(){const dir=path.join(MATERIALS,'practice');const pick=(part)=>findFile(dir,(name)=>name.endsWith('.pdf')&&name.includes(part));return[
  {book:'必考词',file:pick('必考词Unit01-26'),name:'【1】必考词Unit01-26配套练习合集.pdf'},
  {book:'基础词',file:pick('基础词Unit01-30'),name:'【2】基础词Unit01-30配套练习合集.pdf'},
  {book:'简单基础词',file:pick('简单基础词Unit31'),name:'简单基础词Unit31配套练习合集.pdf'},
  {book:'2200核心词',file:pick('2200核心词'),name:'【02】考研英语2200核心词配套练习v1.0.pdf'},
  {book:'超纲词',file:pick('超纲词A-Z'),name:'【4】超纲词A-Z配套练习合集.pdf'},
  {book:'补充词',file:pick('补充词1-18'),name:'【5】补充词1-18配套练习合集.pdf'},
];}
function parsePractice(spec,mapping){
  const errors=[];if(!spec.file)return{rows:[],stats:{source:spec.book,file:spec.name,candidateRows:0,parsedRows:0,validRows:0,parseRate:0,missingRows:0,uniqueWords:0},errors:[`${spec.book}: practice PDF not found`]};
  const text=extractPdfText(spec.file,`practice_${spec.book}.txt`,true);const lines=text.split(/\r?\n/).map(nfkc);const rowStart=/^\s*([A-Za-z][A-Za-z0-9'’./-]*)\s+(\/[^/\n]{1,80}\/|无)\s*(.*)$/;let currentUnit=spec.book==='补充词'?'supplement':null;let current=null;const candidates=[];
  for(const raw of lines){const unit=detectUnit(raw,spec.book);if(unit)currentUnit=unit;const match=rowStart.exec(raw.replace(/\f/g,''));if(match){if(current)candidates.push(current);current={word:clean(match[1]),ipa:clean(match[2]),lines:[match[3]],unit:currentUnit};}else if(current){const value=clean(raw);if(value&&!/^\d+\s*\/\s*\d+/.test(value)&&!value.includes('小红书'))current.lines.push(raw);}}
  if(current)candidates.push(current);
  const rows=candidates.filter((row)=>row.word.length>=2).map((row)=>{const parsed=splitWordRow(row);const unit=row.unit||'unit-unknown';return{...parsed,rawParsed:Boolean(parsed.ipa&&parsed.pos_cn&&parsed.example_en&&parsed.example_cn),source:{book:spec.book,unit,comic_page:workbookPage(mapping,spec.book,unit),file:`materials_purchased/practice/${spec.name}`}}});
  const validRows=rows.filter((row)=>row.rawParsed).length;const stats={source:spec.book,file:spec.name,candidateRows:candidates.length,parsedRows:rows.length,validRows,parseRate:rows.length?Number((validRows/rows.length).toFixed(4)):0,missingRows:rows.length-validRows,uniqueWords:new Set(rows.map((row)=>normWord(row.word))).size};if(!rows.length)errors.push(`${spec.book}: no rows parsed`);return{rows,stats,errors};
}
function comicTextWords(){const output={};const pdf=findFile(path.join(MATERIALS,'comics'),(name)=>name.endsWith('.pdf'));for(let page=1;page<=18;page+=1){const file=path.join(COMIC_TEXT,`page_${String(page).padStart(2,'0')}.txt`);if(!fs.existsSync(file)&&pdf){try{execFileSync('pdftotext',['-f',String(page),'-l',String(page),'-layout','-enc','UTF-8',pdf,file],{stdio:'ignore'});}catch{}}const text=fs.existsSync(file)?fs.readFileSync(file,'utf8'):'';output[page]=[...text.matchAll(/\b[A-Za-z][A-Za-z'’-]{2,}\b/g)].map((m)=>normWord(m[0])).filter(Boolean);}return output;}

function buildWords(){
  const mapping=parseWorkbookMapping();const specs=practiceSpecs();const parsed=specs.map((spec)=>({spec,...parsePractice(spec,mapping)}));const comicTokens=comicTextWords();const supplementalRows=parsed.find((entry)=>entry.spec.book==='补充词')?.rows||[];const supplementMap=new Map(supplementalRows.map((row)=>[normWord(row.word),row.word]));const pageWords={};
  for(let page=1;page<=18;page+=1){const picked=[];for(const token of comicTokens[page]||[]){if(!supplementMap.has(token)||picked.includes(supplementMap.get(token)))continue;picked.push(supplementMap.get(token));}for(const word of supplementalRows.map((row)=>row.word).filter((word)=>!picked.includes(word))){if(picked.length>=18)break;picked.push(word);}pageWords[page]=picked.slice(0,18);}
  for(const row of supplementalRows){const page=Number(Object.entries(pageWords).find(([,words])=>words.some((word)=>normWord(word)===normWord(row.word)))?.[0]||0);if(page)row.source.comic_page=page;}
  const outlinePath=path.resolve(ROOT,'..','eng-echo','echo-type','public','wordbooks','kaoyan-outline.json');let outline=[];const errors=parsed.flatMap((entry)=>entry.errors);try{outline=jsonRead(outlinePath);}catch{errors.push(`大纲文件无法读取：${outlinePath}`);}const byWord=new Map();let duplicateMergedCount=0;
  const add=(row,sourceOverride=null)=>{const key=normWord(row.word);if(!key)return;const source=sourceOverride||row.source;if(!byWord.has(key))byWord.set(key,{...row,sources:[source]});else{duplicateMergedCount+=1;const existing=byWord.get(key);for(const field of ['ipa','pos_cn','example_en','example_cn'])if(!existing[field]&&row[field])existing[field]=row[field];if(!existing.sources.some((item)=>JSON.stringify(item)===JSON.stringify(source)))existing.sources.push(source);}};
  for(const entry of parsed)for(const row of entry.rows)add(row);
  let outlineOverlapCount=0;let outlineAddedCount=0;for(const item of outline){const key=normWord(item?.word);if(!key)continue;const source={book:'5528大纲',unit:'outline',comic_page:null,file:'eng-echo/echo-type/public/wordbooks/kaoyan-outline.json'};if(byWord.has(key)){outlineOverlapCount+=1;add({word:item.word,ipa:'',pos_cn:clean(item.definition),example_en:clean(item.sentence),example_cn:'',source});}else{outlineAddedCount+=1;add({word:clean(item.word),ipa:'',pos_cn:clean(item.definition),example_en:clean(item.sentence),example_cn:'',source});}}
  const rows=[...byWord.values()];const words=rows.map((row,index)=>{const word=row.word;const slug=normWord(word).replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')||`word-${index}`;const meaning=row.pos_cn||'词义待补';const exampleEn=row.example_en||'Example sentence pending source repair.';const exampleCn=row.example_cn||'中文例句待补';const distractors=rows.filter((other)=>normWord(other.word)!==normWord(word)).slice(index%Math.max(1,rows.length-1),index%Math.max(1,rows.length-1)+2).map((other)=>other.word);while(distractors.length<2)distractors.push('review');const primary=row.sources[0]||{book:'本地资料',unit:'unknown',comic_page:null,file:''};return{id:`s4b-word-${slug}-${String(index).padStart(4,'0')}`,kind:'vocab',subject:'english',domain:'考研词库全量',book:'kaoyan',word,ipa:row.ipa||'',phonetic:row.ipa||'',pos_cn:meaning,pos:meaning,meaningZh:meaning,example_en:exampleEn,example_cn:exampleCn,example:`${exampleEn} ${exampleCn}`,options:[word,...distractors],answerIndex:0,explanation:`${word}：${meaning}`,difficulty:3,holdout:false,tags:['s4b','vocabulary','purchased-personal-use'],source:{type:'licensed',title:`${primary.book} ${primary.unit}`,locator:primary.file,license:'purchased-personal-use'},sources:row.sources};});
  const sourceStats=parsed.map((entry)=>entry.stats);const missingFieldCount=words.reduce((total,item)=>total+['ipa','pos_cn','example_en','example_cn'].filter((field)=>!item[field]||/待补|pending/.test(item[field])).length,0);const stats={stage:'S4b',rawRowCount:sourceStats.reduce((sum,item)=>sum+item.parsedRows,0),uniqueWordCount:words.length,duplicateMergedCount,outlineCount:outline.length,outlineOverlapCount,outlineAddedCount,missingFieldCount,outlineFile:outlinePath,sourceStats,errors,gaps:sourceStats.filter((item)=>item.missingRows).map((item)=>`${item.source} 缺字段行 ${item.missingRows}`)};return{payload:{schemaVersion:'2.0',bankId:'echo-merge-s4b-words',version:'0.1.0',license:{name:'purchased-personal-use',sourceUrl:'urn:local:purchased-personal-use',rightsVerified:true},items:words},stats,pageWords};
}

function parseOptions(segment){
  const source=String(segment||'');
  const normalized=source.replace(/\bE([A-G])\]/g,'[$1]').replace(/(^|\s)([A-G])\]/gm,'$1[$2]').replace(/\[\s*([A-G])\s*(?:J|\])?/g,'[$1]');
  const labels=[...normalized.matchAll(/\[\s*([A-G])\s*\]/g)];
  return labels.map((match,index)=>[match[1].toUpperCase(),clean(normalized.slice(match.index+match[0].length,labels[index+1]?.index??normalized.length)).replace(/^[-–—\s]+/,'')]).filter((pair)=>pair[1]);
}
function parseAnswerMap(text){
  const map=new Map();
  const normalized=nfkc(text).replace(/[lI](?=\s*[.．]?\s*[A-G]\b)/g,'1').replace(/[Oo](?=\s*[.．]?\s*[A-G]\b)/g,'0');
  const patterns=[
    /(?:^|\s)(\d{1,2})\s*[.．_]?\s*([A-G])(?=\s|$)/g,
    /(?:^|\s)(\d{1,2})\s*[.．_]?\s*[:：]?\s*\[\s*([A-G])\s*\]/g,
    /(?:^|\s)(\d{1,2})\s*[.．_]?\s*(?:【\s*答\s*案\s*】|答\s*案)\s*[:：]?\s*\[?\s*([A-G])\s*\]?/g,
    /(?:^|\s)(\d{1,2})\s*[.．_]?\s*答案\s*[:：]?\s*([A-G])/g,
  ];
  for(const pattern of patterns)for(const match of normalized.matchAll(pattern)){const n=Number(match[1]);const letter=match[2].toUpperCase();if(n>=1&&n<=50&&/^[A-G]$/.test(letter)&&!map.has(n))map.set(n,letter);}
  return map;
}
function answersForYear(text,year){
  const source=nfkc(text);const marks=[...source.matchAll(new RegExp(`(?:^|\\n)\\s*[.\\[]?${year}年[^\\n]*答案`, 'g'))];
  if(!marks.length){const generic=[...source.matchAll(/(?:^|\n)\s*(\d{4})年[^\n]*答案/g)];const index=generic.findIndex((m)=>Number(m[1])===year);if(index>=0){const start=generic[index].index;const end=generic[index+1]?.index??source.length;return source.slice(start,end);}}
  if(marks.length){const start=marks[0].index;const next=marks.find((m)=>m.index>start);return source.slice(start,next?.index??source.length);}
  return source;
}
function answerPdfFor(spec){
  const dir=path.join(MATERIALS,spec.exam);
  if(spec.year>=2010&&spec.year<=2023)return findFile(dir,(name)=>name.includes(spec.exam==='exam_en1'?'2010-2023英语一真题答案速查合集':'2010-2023年真题答案速查合集'));
  if(spec.year===2024)return findFile(dir,(name)=>name.includes('2024考研英语')&&name.includes('答案')&&name.endsWith('.pdf'));
  if(spec.year===2026)return findFile(dir,(name)=>name.includes('2026年考研')&&name.includes('英语')&&(name.includes('答案')||name.includes('解析'))&&name.endsWith('.pdf'));
  return null;
}
function paperPdfFor(spec){
  const dir=path.join(MATERIALS,spec.exam);const files=materialFiles(dir);
  if(spec.year>=2010&&spec.year<=2024)return files.find((file)=>path.basename(file).startsWith(`${spec.year}年`)&&file.endsWith('.pdf')&&!path.basename(file).includes('答案'));
  return files.find((file)=>path.basename(file).startsWith('2026年全国硕士研究生招生考生')&&path.basename(file).includes(spec.exam==='exam_en1'?'英语一':'英语二')&&file.endsWith('.pdf'));
}
function extractExamItems(spec,paperText,answerMap){
  const errors=[];const itemsPush=[];const labels=['A','B','C','D'];const normalized=nfkc(paperText).replace(/\u000c/g,'\n');
  const sectionMatch=normalized.match(/Section\s*I(?!I)[\s\S]*?(?=Section\s*II|$)/i);const cloze=sectionMatch?.[0]||normalized;
  const readingStartMatch=normalized.match(/(?:Section\s*II[\s\S]*?(?:Part\s*A|PartA)|Reading\s+Comprehension)/i);const readingStart=readingStartMatch?readingStartMatch.index:0;const readingTail=normalized.slice(readingStart);const readingEndMatch=readingTail.match(/(?:^|\n)\s*Part\s*B\b|(?:^|\n)\s*Section\s*III\b/im);const reading=readingTail.slice(0,readingEndMatch?.index??readingTail.length);
  const firstOption=cloze.search(/(?:^|\n)\s*1\s*[.．]\s*(?:\[\s*A\s*\]|A\b)/m);const clozeArea=firstOption>=0?cloze.slice(firstOption):cloze;
  const clozeHeads=[...clozeArea.matchAll(/(?:^|\n)\s*(\d{1,2})\s*[.．]\s*(?:\[\s*A\s*\]|A\b)/g)].filter((m)=>Number(m[1])>=1&&Number(m[1])<=20);
  const context=clean(cloze.slice(0,firstOption>=0?firstOption:cloze.length)).slice(-2600);
  for(let number=1;number<=20;number+=1){
    const head=clozeHeads.find((m)=>Number(m[1])===number);const next=clozeHeads.find((m)=>Number(m[1])===number+1);const segment=head?clozeArea.slice(head.index,next?.index??clozeArea.length):'';let pairs=parseOptions(segment);
    const optionStatus=pairs.length===4?'verified':'gap';if(optionStatus==='gap')errors.push(`完形第${number}题选项不足`);
    const answerLetter=answerMap.get(number);const answerIndex=answerLetter&&labels.includes(answerLetter)?labels.indexOf(answerLetter):null;
    itemsPush.push({id:`s4b-${spec.year}-${spec.exam}-cloze-${String(number).padStart(2,'0')}`,kind:'mcq',subject:'english',domain:'考研真题完形',prompt:`${spec.year} 英语${spec.exam==='exam_en1'?'一':'二'} 完形填空第 ${number} 空`,passage:context,options:pairs.slice(0,4).map((pair)=>pair[1]),optionStatus,answerIndex,answerStatus:answerIndex===null?'missing':'verified',explanation:answerIndex===null?'答案待核对':`答案来自 ${spec.answerRel}`,difficulty:4,holdout:false,tags:['s4b','cloze',String(spec.year),`english-${spec.exam.slice(-3)}`],questionNo:number,section:'Use of English',source:{type:'licensed',title:`${spec.year} 年考研英语${spec.exam==='exam_en1'?'一':'二'}真题`,locator:`${spec.exam}/${spec.year}/cloze/${number}`,license:'purchased-personal-use'}});
  }
  const qHeads=[...reading.matchAll(/(?:^|\n)\s*(2\s*[1-9]|3\s*\d|4\s*0)\s*[.．]\s*/g)];
  if(qHeads.length<20)errors.push(`阅读题号识别 ${qHeads.length}/20`);
  for(let index=0;index<qHeads.length;index+=1){const head=qHeads[index];const number=Number(head[1].replace(/\s+/g,''));const end=qHeads[index+1]?.index??reading.length;const segment=reading.slice(head.index+head[0].length,end).split(/\n\s*Text\s+\d+/i)[0];const pairs=parseOptions(segment);const optionStatus=pairs.length===4?'verified':'gap';if(optionStatus==='gap')errors.push(`阅读第${number}题选项不足`);const answerLetter=answerMap.get(number);const answerIndex=answerLetter&&labels.includes(answerLetter)?labels.indexOf(answerLetter):null;itemsPush.push({id:`s4b-${spec.year}-${spec.exam}-reading-${String(number).padStart(2,'0')}`,kind:'mcq',subject:'english',domain:'考研真题阅读 Part A',prompt:clean(segment.split(/\[\s*A\s*\]/i)[0])||`${spec.year} 英语${spec.exam==='exam_en1'?'一':'二'} 阅读第 ${number} 题`,options:pairs.slice(0,4).map((pair)=>pair[1]),optionStatus,answerIndex,answerStatus:answerIndex===null?'missing':'verified',explanation:answerIndex===null?'答案待核对':`答案来自 ${spec.answerRel}`,difficulty:4,holdout:false,tags:['s4b','reading','part-a',String(spec.year),`english-${spec.exam.slice(-3)}`],questionNo:number,section:'Reading Comprehension Part A',source:{type:'licensed',title:`${spec.year} 年考研英语${spec.exam==='exam_en1'?'一':'二'}真题`,locator:`${spec.exam}/${spec.year}/reading/${number}`,license:'purchased-personal-use'}});}
  return {items:itemsPush,errors};
}

function buildExams(){
  const allItems=[];const paperMeta=[];const errors=[];const years=[...Array.from({length:15},(_,i)=>2010+i),2026];
  for(const exam of ['exam_en1','exam_en2']){
    const answerCache={};
    for(const year of years){const spec={year,exam,answerRel:`materials_purchased/${exam}/${year} answer`};const paper=paperPdfFor(spec);if(!paper){errors.push(`${exam} ${year}: 试卷未找到`);continue;}let answerFile=answerPdfFor(spec);let answerText='';if(answerFile){const cacheName=`answer_${exam}_${path.basename(answerFile)}.txt`.replace(/[^\w.-]+/g,'_');answerText=extractPdfText(answerFile,cacheName,false);}else errors.push(`${exam} ${year}: 答案文件未找到`);const answerSection=year>=2010&&year<=2023?answersForYear(answerText,year):answerText;const answerMap=parseAnswerMap(answerSection);const paperText=extractPdfText(paper,`paper_${exam}_${year}.txt`,false);const parsed=extractExamItems(spec,paperText,answerMap);const expected=40;const meta={year,exam,paper:`materials_purchased/${exam}/${path.basename(paper)}`,answerSource:answerFile?`materials_purchased/${exam}/${path.basename(answerFile)}`:null,answerCount:answerMap.size,itemCount:parsed.items.length,expectedItems:expected,clozeCount:parsed.items.filter((item)=>item.section==='Use of English').length,readingCount:parsed.items.filter((item)=>item.section.endsWith('Part A')).length,missingAnswers:parsed.items.filter((item)=>item.answerIndex===null).length,errors:parsed.errors};paperMeta.push(meta);allItems.push(...parsed.items);for(const issue of parsed.errors)errors.push(`${exam} ${year}: ${issue}`);}
  }
  const scanGaps=['materials_purchased/exam_en1/2025年考研英语一真题.pdf（扫描件，未纳入可复制题库）','materials_purchased/exam_en2/2025年考研英语二真题.pdf（扫描件，未纳入可复制题库）'];
  const stats={stage:'S4b',yearsIncluded:years,exams:['en1','en2'],paperCount:paperMeta.length,expectedItems:paperMeta.reduce((sum,item)=>sum+item.expectedItems,0),totalItems:allItems.length,clozeItems:allItems.filter((item)=>item.section==='Use of English').length,readingItems:allItems.filter((item)=>item.section.endsWith('Part A')).length,missingAnswerItems:allItems.filter((item)=>item.answerIndex===null).length,paperMeta,scanGaps,errors};
  const payload={schemaVersion:'2.0',bankId:'echo-merge-s4b-exams',version:'0.1.0',license:{name:'purchased-personal-use',sourceUrl:'urn:local:purchased-personal-use',rightsVerified:true},items:allItems};
  return {payload,stats};
}

async function withLocalServer(filePath,fn){
  const server=http.createServer((req,res)=>{if(req.url==='/'||req.url==='/index.html'){res.writeHead(200,{'content-type':'application/pdf'});res.end(fs.readFileSync(filePath));}else{res.writeHead(404);res.end();}});await new Promise((resolve)=>server.listen(0,'127.0.0.1',resolve));const address=server.address();try{return await fn(`http://127.0.0.1:${address.port}/index.html`);}finally{await new Promise((resolve)=>server.close(resolve));}}
async function capturePdfPage(browserUrl,pageNumber){
  const browser=await launchChromium();
  try{
    const context=await browser.newContext({viewport:{width:1100,height:1500},deviceScaleFactor:1});const tab=await context.newPage();await tab.goto(browserUrl,{waitUntil:'domcontentloaded'});await tab.waitForTimeout(1500);const frame=tab.frames().find((item)=>item.url().startsWith('chrome-extension://mhjfbmdgcfjbbpaeojofohoefgiehjai/'))||tab;const toggle=frame.locator('#sidenavToggle');if(await toggle.count())await toggle.click().catch(()=>{});const selector=frame.locator('#pageSelector');if(await selector.count()){await selector.fill(String(pageNumber));await selector.press('Enter').catch(()=>{});}await tab.waitForTimeout(600);const zoom=frame.locator('input[aria-label="缩放级别"]');if(await zoom.count()){await zoom.fill('25%');await zoom.press('Enter').catch(()=>{});}await tab.waitForTimeout(500);const clip={x:166,y:56,width:768,height:1376};const png=await tab.screenshot({type:'png',clip});const converted=await tab.evaluate(async({data})=>{const bytes=Uint8Array.from(atob(data),c=>c.charCodeAt(0));const blob=new Blob([bytes],{type:'image/png'});const url=URL.createObjectURL(blob);const img=new Image();img.src=url;await new Promise((resolve,reject)=>{img.onload=resolve;img.onerror=reject;});const canvas=document.createElement('canvas');canvas.width=img.naturalWidth;canvas.height=img.naturalHeight;canvas.getContext('2d').drawImage(img,0,0);for(const quality of [.84,.72,.6,.5,.4]){const webp=canvas.toDataURL('image/webp',quality);const body=atob(webp.split(',')[1]);if(body.length<=300*1024||quality===.4)return{data:webp.split(',')[1],width:canvas.width,height:canvas.height,bytes:body.length,quality};}return null;},{data:png.toString('base64')});if(!converted)throw new Error(`PDF page ${pageNumber}: webp conversion failed`);return converted;
  }finally{await browser.close();}
}
async function renderComicImages(){
  const pdf=findFile(path.join(MATERIALS,'comics'),(name)=>name.endsWith('.pdf'));const errors=[];const items=[];if(!pdf){errors.push('漫画 PDF 未找到');return{schemaVersion:'2.0',kind:'s4b-comic-scenes',source:'purchased-personal-use',items,errors};}
  await withLocalServer(pdf,async(url)=>{for(let page=1;page<=18;page+=1){try{const fileName=`s4b_comic_page_${String(page).padStart(2,'0')}.webp`;const outputFile=path.join(COMIC_OUT,fileName);let rendered;if(fs.existsSync(outputFile)&&fs.statSync(outputFile).size<=300*1024){rendered={width:768,height:1376,bytes:fs.statSync(outputFile).size,quality:'cached'};}else{rendered=await capturePdfPage(url,page);fs.writeFileSync(outputFile,Buffer.from(rendered.data,'base64'));}const words=buildWordsCache.pageWords[page]||[];const text=fs.existsSync(path.join(COMIC_TEXT,`page_${String(page).padStart(2,'0')}.txt`))?fs.readFileSync(path.join(COMIC_TEXT,`page_${String(page).padStart(2,'0')}.txt`),'utf8'):'';const hotspots=words.map((word,index)=>({word,x:12+(index%4)*25,y:12+Math.floor(index/4)*18,zx:16,zy:10,source:{book:'补充词',unit:`page-${page}`,comic_page:page}}));items.push({id:`s4b-comic-page-${String(page).padStart(2,'0')}`,kind:'comic-scene',page,title:`补充词漫画 · 第 ${page} 页`,image:`s4b/comics/${fileName}`,width:rendered.width,height:rendered.height,bytes:rendered.bytes,quality:rendered.quality,words,textLayer:clean(text).slice(0,5000),source:{type:'licensed',title:'补充词1-18漫画版 v1.0',locator:`materials_purchased/comics/补充词1-18漫画版v1.0.pdf page ${page}`,license:'purchased-personal-use'},hotspots});}catch(error){errors.push(`page ${page}: ${error.message}`);}}});
  items.sort((a,b)=>a.page-b.page);return{schemaVersion:'2.0',kind:'s4b-comic-scenes',source:'purchased-personal-use',pdf:'materials_purchased/comics/补充词1-18漫画版v1.0.pdf',items,errors};
}

function loadItems(file,keys=['items']){try{const value=jsonRead(file);for(const key of keys)if(Array.isArray(value?.[key]))return value[key];return Array.isArray(value)?value:[];}catch{return[];}}
function buildFormalData(){
  const sources=[
    {name:'inputs/mba/question-bank.sample.json',file:path.join(ROOT,'inputs','mba','question-bank.sample.json'),keys:['items','questions']},
    {name:'content/bank.v2.json',file:path.join(ROOT,'content','bank.v2.json')},
    {name:'content/readings.s3.json',file:path.join(ROOT,'content','readings.s3.json')},
    {name:'content/scenes/interview_v3.json',file:path.join(ROOT,'content','scenes','interview_v3.json')},
    {name:'content/scenes/meeting_v3.json',file:path.join(ROOT,'content','scenes','meeting_v3.json')},
    {name:'content/scenes/study_v3.json',file:path.join(ROOT,'content','scenes','study_v3.json')},
  ];
  const raw=[];const sourceStats=[];for(const source of sources){let items=loadItems(source.file,source.keys||['items']);if(source.name.startsWith('inputs/mba'))items=items.map((item)=>({...item,kind:item.kind||'mcq',subject:item.subject||'mba',answerIndex:Number.isInteger(item.answerIndex)?item.answerIndex:item.answer}));if(!items.length&&source.name.includes('/scenes/')){const scene=jsonRead(source.file);items=[{...scene,id:scene.sceneId,kind:'scene'}];}sourceStats.push({source:source.name,rawCount:items.length});for(const item of items)raw.push({...item,sourcePath:source.name});}
  const byId=new Map();let duplicateCount=0;for(const item of raw){const key=String(item.id||`${item.kind||'item'}:${item.prompt||item.word||item.title||raw.indexOf(item)}`);if(byId.has(key)){duplicateCount+=1;continue;}byId.set(key,item);}
  const items=[...byId.values()];const payload={schemaVersion:'2.0',bankId:'echo-merge-s4b-formal',version:'0.1.0',license:{name:'mixed-local-formal-data',sourceUrl:'urn:local:formal-data',rightsVerified:true},items};const stats={stage:'S4b',sources:sourceStats,rawCount:raw.length,uniqueCount:items.length,duplicateCount,mergedExistingBank:'content/bank.v2.json',mbaFormalSource:'inputs/mba/question-bank.sample.json'};return{payload,stats};
}

function escapeHtml(value){return String(value??'').replace(/[&<>"']/g,(char)=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));}
function buildHtml({words,exams,comics,formal}){
  const imageItems=comics.items.map((item)=>{const file=path.join(DIST,item.image);const imageData=fs.existsSync(file)?`data:image/webp;base64,${fs.readFileSync(file).toString('base64')}`:'';return {...item,imageData};});
  const data={words:words.payload,exams:exams.payload,comics:{...comics,items:imageItems},formal:formal.payload,stats:{words:words.stats,exams:exams.stats,comics:{pages:comics.items.length,errors:comics.errors},formal:formal.stats}};
  const serialized=JSON.stringify(data).replace(/<\/script/gi,'<\\/script');
  const css=`:root{color-scheme:light;--ink:#17202a;--muted:#627080;--line:#dfe6ee;--accent:#2563eb;--accent-soft:#eef4ff;--ok:#0f766e;--bad:#b42318}*{box-sizing:border-box}body{margin:0;background:#f6f8fb;color:var(--ink);font:15px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}header{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);z-index:5}.wrap{max-width:1080px;margin:auto;padding:16px}.top{display:flex;align-items:center;justify-content:space-between;gap:12px}.brand{font-weight:750;letter-spacing:.02em}.license{font-size:12px;color:var(--muted)}nav{display:flex;gap:8px;overflow:auto;padding-top:10px}nav a{color:var(--muted);text-decoration:none;padding:7px 10px;border-radius:8px;white-space:nowrap}nav a.active{color:var(--accent);background:var(--accent-soft);font-weight:650}main{padding:24px 16px}.panel{max-width:1080px;margin:0 auto}.hero{margin-bottom:18px}.hero h1{font-size:clamp(26px,5vw,42px);line-height:1.1;margin:0 0 8px}.hero p{color:var(--muted);margin:0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}.card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px;box-shadow:0 5px 18px #182b4610}.eyebrow{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}.term{font-size:34px;font-weight:760;letter-spacing:-.02em;margin:7px 0}.phonetic{color:var(--muted);font-family:ui-monospace,monospace}.chips{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}.chip{font-size:12px;padding:4px 8px;border:1px solid var(--line);border-radius:99px;color:var(--muted)}button{border:1px solid #b9c7da;background:#fff;border-radius:9px;padding:9px 12px;font:inherit;cursor:pointer}button.primary{background:var(--accent);border-color:var(--accent);color:#fff}.answer-panel{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}.safe{color:var(--muted);font-size:13px}.search{width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:10px;font:inherit;margin:8px 0 14px}.mcq-prompt{font-size:18px;font-weight:650;margin:6px 0 12px}.options{display:grid;gap:8px}.option{width:100%;text-align:left}.option.selected{border-color:var(--accent);background:var(--accent-soft)}.option.correct{border-color:#43a99c;background:#e8faf7}.option.wrong{border-color:#e98d84;background:#fff0ef}.feedback{font-weight:650}.ok{color:var(--ok)}.bad{color:var(--bad)}.comic{overflow:hidden}.comic img{width:100%;display:block;border-radius:12px;background:#eef1f4}.hotspots{display:flex;flex-wrap:wrap;gap:7px;margin-top:10px}.hotspot{font-size:13px}.muted{color:var(--muted)}.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}.stat{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px}.stat b{display:block;font-size:24px}.empty{padding:28px;text-align:center;color:var(--muted)}@media(max-width:520px){main{padding:18px 12px}.wrap{padding:12px}.card{padding:15px}.term{font-size:30px}}`;
  const script=fs.readFileSync(path.join(TMP,'client_s4b.js'),'utf8').replace(/<\/script/gi,'<\\/script');
  return `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Echo Merge S4b</title><style>${css}</style></head><body><header><div class="wrap"><div class="top"><div class="brand">Echo Merge · S4b</div><div class="license">purchased-personal-use · schema 2.0</div></div><nav><a href="#words">词卡</a><a href="#comics">漫画</a><a href="#exam">真题</a><a href="#formal">正式数据</a></nav></div></header><main><div id="app" class="panel"></div></main><script type="application/json" id="s4b-data">${serialized}</script><script>${script}</script></body></html>`;
}

async function main(){
  const words=buildWords();buildWordsCache=words;const exams=buildExams();const comics=await renderComicImages();const formal=buildFormalData();
  writeJson(path.join(OUT,'s4b_words.json'),words.payload);writeJson(path.join(OUT,'s4b_exams.json'),exams.payload);writeJson(path.join(OUT,'s4b_comics.json'),comics);writeJson(path.join(OUT,'s4b_formal.json'),formal.payload);
  writeJson(path.join(DIST,'s4b','s4b_comics.json'),comics);writeJson(path.join(OUT,'s4b_counts.json'),{stage:'S4b',generatedAt:new Date().toISOString(),words:words.stats,exams:exams.stats,comics:{pages:comics.items.length,errors:comics.errors,items:comics.items.map(({imageData,...item})=>item)},formal:formal.stats,netemFullList:{found:false,searchRoot:path.resolve(ROOT,'..','eng-echo')}});
  const html=buildHtml({words,exams,comics,formal});fs.writeFileSync(path.join(DIST,'ECHO_MERGE_S4b_v0.1.html'),html,'utf8');
  console.log(JSON.stringify({words:words.stats,exams:exams.stats,comics:{pages:comics.items.length,errors:comics.errors},formal:formal.stats,htmlBytes:Buffer.byteLength(html)},null,2));
}
main().catch((error)=>{console.error(error.stack||error);process.exitCode=1;});
