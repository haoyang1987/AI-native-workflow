export class SmoudThreeShell {
    constructor() {
        this.paused = false;
        this.volume = 1;
        this.interactions = 0;
        this.handlers = new Map();
    }
    on(event, handler) {
        if (!this.handlers.has(event))
            this.handlers.set(event, new Set());
        this.handlers.get(event).add(handler);
    }
    emit(event, value) {
        this.handlers.get(event)?.forEach((handler) => handler(value));
    }
    start() {
        document.addEventListener('visibilitychange', () => {
            if (document.hidden)
                this.pause();
            else
                this.resume();
        });
        this.emit('resize', { width: window.innerWidth, height: window.innerHeight });
    }
    pause() {
        if (this.paused)
            return;
        this.paused = true;
        this.emit('pause');
    }
    resume() {
        if (!this.paused)
            return;
        this.paused = false;
        this.emit('resume');
    }
    setVolume(value) {
        this.volume = Math.max(0, Math.min(1, value));
        this.emit('volume', this.volume);
    }
    interaction() {
        this.interactions += 1;
        this.emit('interaction', this.interactions);
    }
    finish() {
        this.emit('finish');
    }
    cta() {
        const w = window;
        try {
            if (w.FbPlayableAd?.onCTAClick)
                w.FbPlayableAd.onCTAClick();
            if (w.mraid?.open)
                w.mraid.open(w.__WOS1_STORE_URL || '');
            else if (w.super_html?.download)
                w.super_html.download();
        }
        catch {
            // file:// prototype: keep CTA local when no provider shell exists.
        }
        document.body.dataset.cta = 'clicked';
    }
}
export const smoud = new SmoudThreeShell();
