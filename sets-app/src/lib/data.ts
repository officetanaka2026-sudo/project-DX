// 試作用のサンプルデータ。本番ではサーバー（Supabase）から取得する。
export type Area = 'shonan' | 'chiba-n' | 'chiba-s';
export const AREAS: { id: Area; label: string }[] = [
  { id: 'shonan', label: '湘南' },
  { id: 'chiba-n', label: '千葉北' },
  { id: 'chiba-s', label: '千葉南' },
];

export type Spot = { id: string; name: string; area: Area; lat: number; lng: number; wind: string; outlook: string };
export const SPOTS: Spot[] = [
  { id: 'tsujido', name: '辻堂', area: 'shonan', lat: 35.3208, lng: 139.4436, wind: '北東 弱い', outlook: '10時ごろから南西風で崩れそう' },
  { id: 'kugenuma', name: '鵠沼', area: 'shonan', lat: 35.3134, lng: 139.4708, wind: '北東 弱い', outlook: '昼まではこのまま' },
  { id: 'chigasaki', name: '茅ヶ崎パーク', area: 'shonan', lat: 35.3191, lng: 139.4057, wind: '北 弱い', outlook: '潮が上げてきたら割れにくくなる' },
  { id: 'shichirigahama', name: '七里ヶ浜', area: 'shonan', lat: 35.3036, lng: 139.5118, wind: '北東 やや強い', outlook: '午後は風が抜けて小さくなる' },
  { id: 'ichinomiya', name: '一宮', area: 'chiba-n', lat: 35.3711, lng: 140.3964, wind: '西 弱い', outlook: '夕方までオフショア' },
  { id: 'shidashita', name: '志田下', area: 'chiba-n', lat: 35.3841, lng: 140.4005, wind: '西 弱い', outlook: '混雑はこれから増えそう' },
  { id: 'taito', name: '太東', area: 'chiba-n', lat: 35.3333, lng: 140.4108, wind: '北西 弱い', outlook: 'サイズは昼に少し上がる' },
  { id: 'katakai', name: '片貝', area: 'chiba-n', lat: 35.5437, lng: 140.4573, wind: '北西 やや強い', outlook: '午後は風が強まる' },
  { id: 'kamogawa', name: '鴨川', area: 'chiba-s', lat: 35.1037, lng: 140.1074, wind: '北 弱い', outlook: 'うねりが残って昼もいけそう' },
  { id: 'hirasuna', name: '平砂浦', area: 'chiba-s', lat: 34.9327, lng: 139.8312, wind: '北東 弱い', outlook: '朝のうちが勝負' },
];

export const SIZES = ['ひざ', 'こし', 'はら', 'むね', 'かた', 'あたま', 'あたま↑'] as const;
export const FACES = ['きれい', 'ザワザワ', 'ぐちゃぐちゃ'] as const;
export const CROWDS = ['空いてる', '普通', '混んでる'] as const;
export type Size = (typeof SIZES)[number];
export type Face = (typeof FACES)[number];
export type Crowd = (typeof CROWDS)[number];

export type User = { handle: string; member: number; followers: number };
export const ME: User = { handle: 'kento_surf', member: 1, followers: 128 };
const U = (handle: string, member: number): User => ({ handle, member, followers: 0 });
export const USERS = {
  yuki: U('yuki.s', 42),
  taka: U('taka_longboard', 7),
  mina: U('mina_wave', 19),
  ryo: U('ryo.chiba', 63),
  sho: U('sho_kamakura', 88),
  aoi: U('aoi.morning', 31),
};
export const FOLLOWING = new Set(['yuki.s', 'taka_longboard', 'aoi.morning']);

export type Post = {
  id: string;
  spotId: string;
  user: User;
  createdAt: number; // ms
  size: Size;
  sizeTo?: Size;
  face: Face;
  crowd: Crowd;
  likes: number;
  liked?: boolean;
  text: string; // 一言タイトル
  score: number; // 投稿者が付けた点数(1〜10)
  details?: string; // 詳細(セット間隔・波数・うねりの方向・波質・今後の予想など。フリーテキスト)
  videoUri?: string; // 自分で撮った動画のみ。サンプル投稿は動画なし（海の色で代用）
  tone: number; // サンプル表示用の海の色味 0〜1
};

const min = 60 * 1000;
const now = Date.now();
const P = (id: string, spotId: string, user: User, ago: number, size: Size, sizeTo: Size | undefined, face: Face, crowd: Crowd, likes: number, text: string, score: number, tone: number, details?: string): Post => ({
  id, spotId, user, createdAt: now - ago * min, size, sizeTo, face, crowd, likes, text, score, tone, details,
});

export const SEED_POSTS: Post[] = [
  P('p1', 'tsujido', USERS.yuki, 12, 'はら', 'むね', 'きれい', '普通', 24, 'セットで胸。早くみんなで入ろう', 8, 0.2, 'セット間隔: 8分くらい\n波数: 1セット5本\nうねり: 南東\n波質: 厚めでパワーあり\n予想: 10時ごろ風が回って崩れそう'),
  P('p2', 'tsujido', USERS.mina, 25, 'はら', 'むね', 'きれい', '普通', 18, '朝イチより形よくなってきた', 8, 0.5, 'セット間隔: 10分\n波数: 4本\nうねり: 南'),
  P('p3', 'tsujido', USERS.sho, 48, 'はら', 'むね', 'きれい', '普通', 15, '人は多いけど波数ある', 7, 0.8),
  P('p4', 'kugenuma', USERS.aoi, 3, 'こし', 'はら', 'ザワザワ', '普通', 7, '少しザワついてきた', 6, 0.4, 'セット間隔: 不規則\n波質: 横から風'),
  P('p5', 'kugenuma', USERS.sho, 33, 'はら', undefined, 'ザワザワ', '混んでる', 4, 'スクール入ってます', 5, 0.6),
  P('p6', 'chigasaki', USERS.ryo, 41, 'ひざ', 'こし', 'きれい', '空いてる', 3, 'ロングなら楽しい', 5, 0.3),
  P('p7', 'shichirigahama', USERS.mina, 58, 'ひざ', undefined, 'きれい', '空いてる', 1, '今日は厳しい', 3, 0.7),
  P('p8', 'ichinomiya', USERS.taka, 9, 'むね', 'かた', 'きれい', '空いてる', 61, '今朝はロング日和。風入る前が勝負', 9, 0.1, 'セット間隔: 7分\n波数: 6本\nうねり: 南東\n波質: 割れ方が優しい'),
  P('p9', 'ichinomiya', USERS.ryo, 22, 'むね', undefined, 'きれい', '普通', 33, '一本長く乗れる', 8, 0.45),
  P('p10', 'shidashita', USERS.yuki, 17, 'かた', 'あたま', 'きれい', '混んでる', 48, 'サイズあり。上級者多め', 8, 0.9),
  P('p11', 'taito', USERS.aoi, 52, 'はら', undefined, 'ザワザワ', '普通', 5, '岬寄りがまだマシ', 5, 0.55),
  P('p12', 'katakai', USERS.ryo, 95, 'こし', undefined, 'ぐちゃぐちゃ', '空いてる', 0, '風強い', 2, 0.65),
  P('p13', 'kamogawa', USERS.sho, 14, 'むね', undefined, 'きれい', '普通', 12, 'マルキ前いい感じ', 8, 0.35),
];

export function spotById(id: string) {
  return SPOTS.find((s) => s.id === id);
}
