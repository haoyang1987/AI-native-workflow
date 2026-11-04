/**
 * Local adapter for the @smoud/playable-sdk event contract used by the public
 * Three template. It keeps pause/resume/volume/finish/CTA in one place while
 * the prototype remains a single file that also works from file://.
 */
export type SmoudEvent = 'resize' | 'pause' | 'resume' | 'volume' | 'finish' | 'interaction';

export class SmoudThreeShell {
  paused = false;
  volume = 1;
  interactions = 0;
  private handlers = new Map<SmoudEvent, Set<(value?: any) => void>>();

  on(event: SmoudEvent, handler: (value?: any) => void): void {
    if (!this.handlers.has(event)) this.handlers.set(event, new Set());
    this.handlers.get(event)!.add(handler);
  }

  emit(event: SmoudEvent, value?: any): void {
    this.handlers.get(event)?.forEach((handler) => handler(value));
  }

  start(): void {
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) this.pause();
      else this.resume();
    });
    this.emit('resize', { width: window.innerWidth, height: window.innerHeight });
  }

  pause(): void {
    if (this.paused) return;
    this.paused = true;
    this.emit('pause');
  }

  resume(): void {
    if (!this.paused) return;
    this.paused = false;
    this.emit('resume');
  }

  setVolume(value: number): void {
    this.volume = Math.max(0, Math.min(1, value));
    this.emit('volume', this.volume);
  }

  interaction(): void {
    this.interactions += 1;
    this.emit('interaction', this.interactions);
  }

  finish(): void {
    this.emit('finish');
  }

  cta(): void {
    const w = window as any;
    try {
      if (w.FbPlayableAd?.onCTAClick) w.FbPlayableAd.onCTAClick();
      if (w.mraid?.open) w.mraid.open(w.__WOS1_STORE_URL || '');
      else if (w.super_html?.download) w.super_html.download();
    } catch {
      // file:// prototype: keep CTA local when no provider shell exists.
    }
    document.body.dataset.cta = 'clicked';
  }
}

export const smoud = new SmoudThreeShell();
