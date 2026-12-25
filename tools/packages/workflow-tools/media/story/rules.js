// Matrix branches share the playable's combat. A boss kill has an explicit victory ending.
import * as base from '../../../../examples/k2-007p01/rules.js';
export const { createState, bot } = base;

export function update(state, input, api, spec) {
  if (state.victoryAt != null) {
    if (state.tick === state.victoryAt + spec.rules.ctaDelay) {
      state.phase = 'cta';
      state.ctaAt = state.tick;
      api.emit('cta', {alive: state.heroes.length});
    }
    return;
  }
  base.update(state, input, api, spec);
  if (state.boss?.hp === 0 && state.heroes.length) {
    state.victoryAt = state.tick;
    state.phase = 'victory';
    api.emit('victory', {alive: state.heroes.length});
  }
}

export function scene(state, spec) {
  const view = base.scene(state, spec);
  view.hud.title = '× ' + state.heroes.length;
  view.hud.subtitle = ['I','II','III'][state.weapon];
  if (view.hud.cta) view.hud.cta = '\u00a0'; // Localized CTA is typeset over this button by the final compositor.
  const endTick = state.victoryAt ?? state.wipeAt;
  if (endTick != null) view.focusZ = Math.min(1.6,(state.tick-endTick)/75);
  if (state.victoryAt != null) {
    // The squad advances through the defeated boss while its victory burst settles.
    const age = state.tick - state.victoryAt;
    for (let i=0; i<16; i++) {
      const phase = (age/60 + i*0.19)%1;
      view.items.push({id:'spark'+i, kind:'debris', x:Math.sin(i*2.4)*phase*3,
        z:-3+Math.cos(i*2.4)*phase*2, y:0.4+3*Math.sin(phase*Math.PI),
        w:0.16,h:0.16,d:0.16,color:i%2?'#ffd27d':'#72f2ce',rot:age/10+i});
    }
  }
  return view;
}
