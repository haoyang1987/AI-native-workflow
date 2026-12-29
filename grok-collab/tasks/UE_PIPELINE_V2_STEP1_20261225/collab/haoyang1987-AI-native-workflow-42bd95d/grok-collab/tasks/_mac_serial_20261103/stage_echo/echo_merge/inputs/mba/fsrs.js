// FSRS-compatible minimal scheduler (v4-style state fields). Pure functions, no dependencies.
export const FSRS_STATE = { NEW: 0, LEARNING: 1, REVIEW: 2, RELEARNING: 3 };
const clamp=(n,a,b)=>Math.min(b,Math.max(a,n));
export function createCard(now=Date.now()){return {due:now, stability:0, difficulty:5, retrievability:0, reps:0, lapses:0, state:FSRS_STATE.NEW, last_review:null};}
export function schedule(card,rating,now=Date.now()){
  const c={...createCard(now),...card}; const r=clamp(Number(rating),1,4); const elapsed=c.last_review?Math.max(0,(now-c.last_review)/86400000):0;
  const retr=c.stability>0?Math.exp(Math.log(0.9)*elapsed/c.stability):0;
  let stability=c.stability, difficulty=c.difficulty, state=c.state;
  if(r===1){c.lapses++; stability=Math.max(0.2,(stability||1)*0.35); difficulty=clamp(difficulty+0.35,1,10); state=FSRS_STATE.RELEARNING;}
  else { const gain=r===2?0.55:r===3?1.0:1.35; stability=Math.max(1,(stability||1)*gain*(1+0.25*(1-retr))); difficulty=clamp(difficulty+(3-r)*0.15-0.1,1,10); state=FSRS_STATE.REVIEW; }
  const interval=Math.max(1,Math.round(stability*(r===1?0.35:r===2?0.7:r===3?1:1.25)));
  return {...c,stability:Number(stability.toFixed(3)),difficulty:Number(difficulty.toFixed(3)),retrievability:Number(retr.toFixed(3)),reps:c.reps+1,state,due:now+interval*86400000,last_review:now,last_rating:r};
}
export function isDue(card,now=Date.now()){return !card?.due||card.due<=now;}
