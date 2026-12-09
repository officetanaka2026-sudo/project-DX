import { useMemo, useState } from 'react';
import { Pressable, StyleSheet, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { SPOTS } from '../../lib/data';
import { distanceKm } from '../../lib/score';
import { useStore } from '../../lib/store';
import { useMyLocation } from '../../lib/location';
import { C, F } from '../../lib/theme';
import { Reel } from '../../components/Reel';
import { tap } from '../../components/ui';

// 動画を縦に見ていく画面。開いた瞬間は「近く」。
type Filter = 'near' | 'follow' | 'all';
const LABEL: Record<Filter, string> = { near: '近く', follow: 'フォロー中', all: 'すべて' };
const ORDER: Filter[] = ['near', 'follow', 'all'];

export default function Videos() {
  const insets = useSafeAreaInsets();
  const { posts, following, me } = useStore();
  const { pos } = useMyLocation();
  const [f, setF] = useState<Filter>('near');
  const list = useMemo(() => {
    let xs = [...posts].sort((a, b) => b.createdAt - a.createdAt);
    if (f === 'follow') xs = xs.filter((p) => following.has(p.user.handle) || p.user.member === me.member);
    if (f === 'near') {
      const near = new Set(SPOTS.filter((s) => distanceKm(pos, s) < 25).map((s) => s.id));
      xs = xs.filter((p) => near.has(p.spotId));
    }
    return xs;
  }, [posts, following, me.member, f, pos]);

  return (
    <View style={{ flex: 1, backgroundColor: '#0E1318' }}>
      <Reel key={f} posts={list} showSpot empty={<Text style={s.empty}>まだ投稿がありません</Text>} />
      <View style={[s.filters, { top: insets.top + 6 }]} pointerEvents="box-none">
        {ORDER.map((k) => (
          <Pressable key={k} onPress={() => { tap(); setF(k); }} hitSlop={10} style={s.fBtn}>
            <Text style={[s.fText, f === k && s.fOn]}>{LABEL[k]}</Text>
            <View style={[s.bar, f === k && { backgroundColor: C.lime }]} />
          </Pressable>
        ))}
      </View>
    </View>
  );
}

const s = StyleSheet.create({
  filters: { position: 'absolute', left: 0, right: 0, flexDirection: 'row', justifyContent: 'center', gap: 22 },
  fBtn: { alignItems: 'center', minHeight: 40, justifyContent: 'center' },
  fText: { fontFamily: F.jpBold, fontSize: 15, color: 'rgba(255,255,255,0.65)' },
  fOn: { color: '#fff' },
  bar: { width: 26, height: 3, borderRadius: 2, marginTop: 4, backgroundColor: 'transparent' },
  empty: { color: '#fff', textAlign: 'center', marginTop: 200, fontFamily: F.jpBold },
});
