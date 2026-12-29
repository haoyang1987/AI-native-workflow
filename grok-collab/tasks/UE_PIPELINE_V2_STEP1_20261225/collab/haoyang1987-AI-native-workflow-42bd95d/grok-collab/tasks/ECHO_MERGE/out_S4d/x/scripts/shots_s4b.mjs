import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { launchChromium, chromePath } from './playwright_runtime.mjs';

const ROOT=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const SHOTS=path.join(ROOT,'shots');
const HTML=path.join(ROOT,'dist','ECHO_MERGE_S4b_v0.1.html');

async function main(){
  await fs.mkdir(SHOTS,{recursive:true});
  const browser=await launchChromium();
  const context=await browser.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true});
  const page=await context.newPage();const pageErrors=[];page.on('pageerror',(error)=>pageErrors.push(error.message));
  const report={passed:false,browser:'Playwright Chromium',executable:chromePath(),viewport:{width:390,height:844},deviceScaleFactor:3,isMobile:true,screenshots:[],evidence:{},pageErrors};
  try{
    await page.goto(`${pathToFileURL(HTML).href}#words`,{waitUntil:'load'});await page.evaluate(()=>localStorage.clear());await page.waitForSelector('#word-card[data-state="before"]');
    const wordState=await page.locator('#word-card').getAttribute('data-state');const wordText=await page.locator('#word-card').innerText();const wordPanels=await page.locator('#word-card .answer-panel').count();
    report.evidence.words={state:wordState,hasAnswerPanel:wordPanels>0,containsMeaningLabel:wordText.includes('释义：'),textExcerpt:wordText.replace(/\s+/g,' ').slice(0,240)};if(wordState!=='before'||wordPanels||wordText.includes('释义：'))throw new Error('词卡作答前状态泄露释义');
    await page.screenshot({path:path.join(SHOTS,'s4b_01_card_no_answer_before.png'),fullPage:true});report.screenshots.push('shots/s4b_01_card_no_answer_before.png');await page.locator('#reveal-word').click();await page.waitForSelector('#word-card[data-state="after"] .answer-panel');report.evidence.wordsAfter={hasAnswerPanel:(await page.locator('#word-card .answer-panel').count())===1};

    await page.goto(`${pathToFileURL(HTML).href}#exam`,{waitUntil:'load'});await page.waitForSelector('#exam-card[data-state="before"]');
    const examState=await page.locator('#exam-card').getAttribute('data-state');const examText=await page.locator('#exam-card').innerText();const answerPanelCount=await page.locator('#exam-card .answer-panel').count();const selectedCount=await page.locator('#exam-card .selected,#exam-card .correct,#exam-card .wrong').count();
    report.evidence.exam={state:examState,hasAnswerPanel:answerPanelCount>0,markedOptionCount:selectedCount,containsFeedback:/回答正确|需要复盘|正确选项：/.test(examText),textExcerpt:examText.replace(/\s+/g,' ').slice(0,260)};if(examState!=='before'||answerPanelCount||selectedCount||report.evidence.exam.containsFeedback)throw new Error('题卡作答前状态泄露答案或反馈');
    await page.screenshot({path:path.join(SHOTS,'s4b_02_mcq_no_answer_before.png'),fullPage:true});report.screenshots.push('shots/s4b_02_mcq_no_answer_before.png');await page.locator('#exam-card .option').first().click();await page.waitForSelector('#exam-card[data-state="after"] .answer-panel');report.evidence.examAfter={hasAnswerPanel:(await page.locator('#exam-card .answer-panel').count())===1,markedOptionCount:await page.locator('#exam-card .correct').count()};
    if(pageErrors.length)throw new Error(`页面运行时错误：${pageErrors.join('；')}`);
    report.passed=true;report.capturedAt=new Date().toISOString();await fs.writeFile(path.join(SHOTS,'s4b_shots.json'),`${JSON.stringify(report,null,2)}\n`,'utf8');console.log(JSON.stringify(report,null,2));
  }finally{await context.close();await browser.close();}
}
main().catch((error)=>{console.error(error.stack||error);process.exitCode=1;});
