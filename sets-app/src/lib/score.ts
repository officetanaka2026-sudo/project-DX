import type { Face, Crowd, Post } from './data';
import { SIZES } from './data';

// 点数 = 直近1時間の投稿者が付けた点数(10点満点)の平均。新しい投稿ほど重く数える。
//   サイズ・面は投稿に必ず付き、混雑は参考表示のみで点数には入れない。
//   投稿がなければ点数なし（–）。
export const WINDOW_MS = 60 * 60 * 1000;

export function postScore(p: Post) {
  return p.score;
}

export type SpotSummary = {
  score: number | null;
  word: string;
  recent: Post[];
  latest?: Post;
  sizeLabel: string;
  count: number;
  face?: Face;
  crowd?: Crowd;
};

export function scoreWord(score: number | null) {
  if (score == null) return '投稿なし';
  if (score >= 8) return 'いい波';
  if (score >= 5) return 'まあまあ';
  return '小さい';
}

function mode<T extends string>(xs: T[]): T | undefined {
  const m = new Map<T, number>();
  xs.forEach((x) => m.set(x, (m.get(x) ?? 0) + 1));
  let best: T | undefined;
  let n = 0;
  m.forEach((v, k) => {
    if (v > n) { best = k; n = v; }
  });
  return best;
}

export function summarize(posts: Post[], now = Date.now()): SpotSummary {
  const sorted = [...posts].sort((a, b) => b.createdAt - a.createdAt);
  const recent = sorted.filter((p) => now - p.createdAt <= WINDOW_MS);
  const latest = sorted[0];
  let score: number | null = null;
  if (recent.length) {
    let w = 0;
    let s = 0;
    recent.forEach((p) => {
      const weight = 1 - ((now - p.createdAt) / WINDOW_MS) * 0.5; // 1時間前の投稿は半分の重み
      s += postScore(p) * weight;
      w += weight;
    });
    score = Math.max(1, Math.min(10, Math.round(s / w)));
  }
  const base = recent.length ? recent : latest ? [latest] : [];
  let sizeLabel = '–';
  if (base.length) {
    const idx = base.flatMap((p) => [SIZES.indexOf(p.size), SIZES.indexOf(p.sizeTo ?? p.size)]);
    const lo = SIZES[Math.min(...idx)];
    const hi = SIZES[Math.max(...idx)];
    sizeLabel = lo === hi ? lo : `${lo}〜${hi}`;
  }
  return {
    score,
    word: scoreWord(score),
    recent,
    latest,
    sizeLabel,
    count: recent.length,
    face: mode(base.map((p) => p.face)),
    crowd: mode(base.map((p) => p.crowd)),
  };
}

export function ago(t: number, now = Date.now()) {
  const m = Math.max(0, Math.round((now - t) / 60000));
  if (m < 1) return 'たった今';
  if (m < 60) return `${m}分前`;
  const h = Math.floor(m / 60);
  return `${h}時間前`;
}

export function distanceKm(a: { lat: number; lng: number }, b: { lat: number; lng: number }) {
  const R = 6371;
  const dLat = ((b.lat - a.lat) * Math.PI) / 180;
  const dLng = ((b.lng - a.lng) * Math.PI) / 180;
  const x = Math.sin(dLat / 2) ** 2 + Math.cos((a.lat * Math.PI) / 180) * Math.cos((b.lat * Math.PI) / 180) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(x));
}

export function distLabel(km: number) {
  return km < 1 ? `${Math.round(km * 1000)}m` : `${km.toFixed(1)}km`;
}
