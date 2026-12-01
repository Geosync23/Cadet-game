// The title song as a sound file, rendered from the game's own music code (nothing recorded off a speaker).
// Opens the game's page, takes its music module (SND.makeMusic, the same createWrenMusic the title screen plays),
// and renders 'titleC' (Ship's log) through the game's master compressor settings in an OfflineAudioContext.
//   node tools/trailer/song.js OUT.wav [seconds=60] [from=5.5]
//   from 5.5: as heard under the title (the first copy starts 5.5 s in, faded in over 2.5 s, the next copy joins 4 s
//   before it ends, as titleTick does). from 0: the whole song from its first bar.
//   TR_NOLOOP=1: no second copy. TR_BARS=2,3,6,...: the song's 16 bars (0 to 15) in another order, any number of them.
const { open } = require('./lib'); const fs = require('fs');
const [out, secs = '60', from = '5.5'] = process.argv.slice(2);
(async () => {
  const g = await open({ hash: '#title', dsf: 1, realClock: true, clean: false });
  const t0 = Date.now();
  const r = await g.page.evaluate(async ([secs, from, noLoop, order]) => {
    const SND = window.__sc('SND'), sr = 48000, off = new OfflineAudioContext(2, sr * secs, sr);
    const master = off.createGain(), comp = off.createDynamicsCompressor();   // buildGraph's master and compressor (section 27)
    comp.threshold.value = -16; comp.knee.value = 12; comp.ratio.value = 4; comp.attack.value = 0.008; comp.release.value = 0.3;
    master.connect(comp); comp.connect(off.destination);
    const m = SND.makeMusic({ ctx: off, dest: master, shipTime: () => ({ day: 3, min: 600, onShift: false }), enabled: true, volume: 0.7, mode: 'schedule', heard: [] });
    const T = m.play('titleC', from > 0 ? { fadeIn: 2.5, from } : { fadeIn: order ? 0.05 : 2.5 });
    if (order) { const src = T.bars.slice(); T.bars.splice(0, T.bars.length, ...order.map(i => src[i])); T.total = T.bars.length * T.len;
      // the song's own level and ending fade were set for 16 bars: set them again for this length (level 3.1 is MLV.titleC; a 2.5 s ending)
      const g = T.out.gain, end = T.startAt + T.total; g.cancelScheduledValues(0); g.setValueAtTime(0, 0); g.linearRampToValueAtTime(3.1, 0.15); g.setValueAtTime(3.1, end - 2.5); g.linearRampToValueAtTime(0, end); }   // TR_BARS: the song's own bars in another order (the same array the scheduler reads)
    T.tick(1e9);
    const info = { startAt: T.startAt, total: T.total, bar: T.len, bars: T.bars.map(b => b.sec && (b.sec.name || b.sec.id || b.si)) };
    const again = T.endsAt() - 4;                          // titleTick: the next copy 4 s before this one ends, faded in over 4 s
    if (!noLoop && again < secs - 0.5) off.suspend(Math.floor(again * sr / 128) * 128 / sr).then(() => { const T2 = m.play('titleC', { fadeIn: 4 }); T2.tick(1e9); info.again = T2.startAt; off.resume(); });
    const buf = await off.startRendering(), L = buf.getChannelData(0), R = buf.getChannelData(1), n = buf.length;
    let peak = 0; for (let i = 0; i < n; i++) peak = Math.max(peak, Math.abs(L[i]), Math.abs(R[i]));
    const pcm = new Int16Array(n * 2); for (let i = 0; i < n; i++) { pcm[2 * i] = Math.max(-1, Math.min(1, L[i])) * 32767; pcm[2 * i + 1] = Math.max(-1, Math.min(1, R[i])) * 32767; }
    const u8 = new Uint8Array(pcm.buffer); let s = ''; const parts = [];
    for (let i = 0; i < u8.length; i += 0x8000) parts.push(String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000)));
    return { info, peak, sr, n, b64: btoa(parts.join('')) };
  }, [+secs, +from, process.env.TR_NOLOOP === '1', process.env.TR_BARS ? process.env.TR_BARS.split(',').map(Number) : null]);
  const pcm = Buffer.from(r.b64, 'base64'), h = Buffer.alloc(44);
  h.write('RIFF', 0); h.writeUInt32LE(36 + pcm.length, 4); h.write('WAVEfmt ', 8); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(2, 22);
  h.writeUInt32LE(r.sr, 24); h.writeUInt32LE(r.sr * 4, 28); h.writeUInt16LE(4, 32); h.writeUInt16LE(16, 34); h.write('data', 36); h.writeUInt32LE(pcm.length, 40);
  fs.writeFileSync(out, Buffer.concat([h, pcm]));
  console.log(JSON.stringify({ out, seconds: r.n / r.sr, peak: +r.peak.toFixed(3), renderMs: Date.now() - t0, info: r.info, errs: g.errs.slice(0, 3) }));
  await g.close();
})().catch(e => { console.error('FAIL', e); process.exit(1); });
