// One explicitly requested, read-only new-session check. No board or file task.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { probe, DESKTOP_ROOT, WORKER_ROOT, BINARY, assertDifferentAccounts } from './worker.mjs';
import { sanitizeDiagnostic } from './diagnostics.mjs';

const runtime = process.argv[2];
if (!runtime || !path.isAbsolute(runtime)) throw new Error('EXPLICIT_CANDIDATE_RUNTIME_REQUIRED');
const { WorkerAppServer, verifyWorker } = await import(pathToFileURL(path.join(runtime,'server/worker-app-server.mjs')));
const directory = path.resolve('output/20260911-executor-stage2/attempts',new Date().toISOString().replace(/[:.]/g,'-')+'-candidate-readonly');
fs.mkdirSync(directory,{ recursive:true,mode:0o700 });
const record = { purpose:'new-session read-only candidate protocol check',requestedModel:'gpt-6-astra',observedModel:'unknown',
  startedAt:new Date().toISOString(),productionConnected:false,modelTask:'reply READY only',toolRequests:0,events:{},usage:'unknown',errors:[] };
let rpc, deadline, finished, closing=false;
const ended = new Promise(resolve => { finished=resolve; });
try {
  const desktop=(await probe(DESKTOP_ROOT)).account, worker=(await probe(WORKER_ROOT)).account;
  assertDifferentAccounts(desktop,worker);
  if (desktop.identityHash!=='299948fdcad876adc5e6205c6b52e68da7a276b7b916d83a9e4f5f219732e79c' || worker.identityHash!=='a38b8d991de8ba39bd4b3c9c640165311c3adacb5779b362ecd325b78e6ac756') throw new Error('ACCOUNT_IDENTITY_CHANGED_STOP');
  const config={cliPath:BINARY,stateRoot:WORKER_ROOT,accountHash:worker.identityHash,desktopAccountHash:desktop.identityHash,model:record.requestedModel};
  rpc=new WorkerAppServer(config);
  rpc.on('message',m=>{
    record.events[m.method]=(record.events[m.method]??0)+1;
    if (m.id!==undefined) { record.toolRequests++;rpc.reject(m.id);return; }
    const p=m.params??{};
    if (m.method==='error') record.errors.push(sanitizeDiagnostic(p.error?.message??p.message??'provider error'));
    if (m.method==='item/completed' && p.item?.type==='agentMessage') record.outputReady=p.item.text.trim()==='READY';
    if (m.method==='thread/tokenUsage/updated') record.usage=p.tokenUsage??'unknown';
    if (m.method==='turn/completed') { record.turnId=p.turn.id;record.terminalStatus=p.turn.status;finished(); }
  });
  rpc.on('disconnect',()=>{if(!closing){record.disconnected=true;finished();}});
  await rpc.initialize();await verifyWorker(rpc,config);
  const result=await rpc.request('thread/start',{cwd:runtime,model:config.model,modelProvider:'openai',sandbox:'read-only',allowProviderModelFallback:false,approvalPolicy:'on-request',approvalsReviewer:'user'});
  if(result.model!==config.model || !result.thread?.id || result.thread.cwd!==runtime)throw new Error('WORKER_THREAD_MISMATCH');
  record.threadId=result.thread.id;record.observedModel=result.model;
  const started=await rpc.request('turn/start',{threadId:record.threadId,model:config.model,approvalPolicy:'on-request',approvalsReviewer:'user',sandboxPolicy:{type:'readOnly',networkAccess:false},
    input:[{type:'text',text:'This is a single read-only transport check, not a software or business task. Do not call any tools, read any files, or modify anything. Reply exactly READY and stop.'}]});
  record.turnId=started.turn?.id;
  deadline=setTimeout(()=>{record.timedOut=true;finished();},120000);
  await ended;clearTimeout(deadline);
  if(record.timedOut && record.turnId)await rpc.request('turn/interrupt',{threadId:record.threadId,turnId:record.turnId});
  const afterDesktop=(await probe(DESKTOP_ROOT)).account,afterWorker=(await probe(WORKER_ROOT)).account;
  record.accountsUnchanged=afterDesktop.identityHash===desktop.identityHash&&afterWorker.identityHash===worker.identityHash;
  record.success=record.terminalStatus==='completed'&&record.outputReady&&record.accountsUnchanged&&!record.timedOut&&!record.disconnected&&!record.errors.length&&!record.toolRequests;
} catch(e) { record.errors.push(/^[A-Z][A-Z0-9_]+$/.test(e.message)?e.message:'CANDIDATE_READONLY_CHECK_FAILED');record.success=false; }
finally { clearTimeout(deadline);closing=true;if(rpc)await rpc.close();record.finishedAt=new Date().toISOString();fs.writeFileSync(path.join(directory,'result.json'),JSON.stringify(record,null,2)+'\n',{mode:0o600}); }
console.log(JSON.stringify({success:record.success,terminalStatus:record.terminalStatus,errors:record.errors,accountsUnchanged:record.accountsUnchanged,resultPath:path.join(directory,'result.json')}));
if(!record.success)process.exitCode=1;
