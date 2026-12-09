import { Pressable, StyleSheet, Text, View } from 'react-native';
import { router, useLocalSearchParams } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { spotById } from '../../lib/data';
import { postScore, summarize } from '../../lib/score';
import { toggleFavorite, useStore } from '../../lib/store';
import { C, F } from '../../lib/theme';
import { Reel } from '../../components/Reel';
import { Sea } from '../../components/Sea';
import { T, tap } from '../../components/ui';

export default function SpotScreen() {
  const { id } = useLocalSearchParams<{ id: string }>();
  const insets = useSafeAreaInsets();
  const { posts, favorites } = useStore();
  const spot = spotById(String(id));
  if (!spot) return <T style={{ padding: 40 }}>ポイントが見つかりません</T>;
  const spotPosts = posts.filter((p) => p.spotId === spot.id).sort((a, b) => b.createdAt - a.createdAt);
  const sum = summarize(spotPosts);
  const fav = favorites.has(spot.id);
  const back = () => (router.canGoBack() ? router.back() : router.replace('/'));

  const bars = spotPosts.slice(0, 8).reverse().map((p) => Math.max(1, Math.min(10, Math.round(postScore(p)))));
  const header = () => (
    <View style={{ flex: 1, backgroundColor: C.bg }}>
      <View style={{ height: '38%' }}>
        <Sea tone={0.35} horizon={0.45} />
        <View style={[s.top, { paddingTop: insets.top + 8 }]}>
          <Pressable onPress={back} hitSlop={12} style={s.circle}><Text style={s.back}>‹</Text></Pressable>
          <Pressable onPress={() => { tap(); toggleFavorite(spot.id); }} hitSlop={10} style={[s.circle, fav && { backgroundColor: C.lime }]}>
            <Text style={{ color: C.ink, fontSize: 16 }}>★</Text>
          </Pressable>
        </View>
      </View>
      <View style={s.sheet}>
        <T style={s.title}>{spot.name}</T>
        <View style={s.metaRow}>
          <View style={[s.badge, { backgroundColor: sum.score != null && sum.score >= 8 ? C.lime : '#EEF0F2' }]}><Text style={s.badgeNum}>{sum.score ?? '–'}</Text></View>
          <T style={s.small}>{sum.word} · 10点満点 · 直近1時間 {sum.recent.length}投稿</T>
        </View>
        <View style={s.grid}>
          {[['サイズ', sum.sizeLabel], ['面', sum.face ?? '–'], ['風', spot.wind]].map(([k, v]) => (
            <View key={k} style={s.cell}><T style={s.k}>{k}</T><T style={s.v}>{v}</T></View>
          ))}
        </View>
        <T style={s.k}>最近の投稿の点数</T>
        <View style={s.chart}>
          {bars.length === 0 && <T style={s.small}>まだ投稿がありません。最初の1本を投稿しよう</T>}
          {bars.map((b, i) => (
            <View key={i} style={{ flex: 1, alignItems: 'center' }}>
              <View style={{ width: 22, height: 6 + b * 6, borderRadius: 4, backgroundColor: b >= 8 ? C.lime : '#DADCE0' }} />
            </View>
          ))}
        </View>
        <T style={s.outlook}>この先　<T style={{ fontFamily: F.jpBold }}>{spot.outlook}</T></T>
        <View style={{ flex: 1 }} />
        {spotPosts.length > 0 && (
          <View style={s.swipe}>
            <Text style={s.caret}>︿</Text>
            <T style={s.swipeText}>上にスワイプで動画を見る（{spotPosts.length}本）</T>
          </View>
        )}
      </View>
    </View>
  );

  return (
    <View style={{ flex: 1, backgroundColor: C.bg }}>
      <Reel posts={spotPosts} header={header} />
    </View>
  );
}

const s = StyleSheet.create({
  top: { position: 'absolute', left: 0, right: 0, top: 0, flexDirection: 'row', justifyContent: 'space-between', paddingHorizontal: 16 },
  circle: { width: 40, height: 40, borderRadius: 20, backgroundColor: '#fff', alignItems: 'center', justifyContent: 'center' },
  back: { fontSize: 28, color: C.ink, lineHeight: 32, marginTop: -2 },
  sheet: { flex: 1, marginTop: -24, backgroundColor: C.bg, borderTopLeftRadius: 28, borderTopRightRadius: 28, paddingHorizontal: 20, paddingTop: 20, paddingBottom: 20 },
  title: { fontFamily: F.jpBlack, fontSize: 28 },
  metaRow: { flexDirection: 'row', alignItems: 'center', gap: 10, marginTop: 8, marginBottom: 16 },
  badge: { borderRadius: 10, paddingHorizontal: 12, paddingVertical: 2 },
  badgeNum: { fontFamily: F.numHeavy, fontSize: 24, lineHeight: 32, color: C.ink },
  small: { color: C.sub, fontSize: 13 },
  grid: { flexDirection: 'row', paddingBottom: 14, marginBottom: 12, borderBottomWidth: 1, borderBottomColor: C.line },
  cell: { flex: 1 },
  k: { color: C.sub, fontSize: 12, fontFamily: F.jpMed },
  v: { fontFamily: F.jpBlack, fontSize: 19, marginTop: 2 },
  chart: { flexDirection: 'row', alignItems: 'flex-end', height: 72, marginTop: 8, borderBottomWidth: 1, borderBottomColor: C.line },
  outlook: { fontSize: 13, color: C.sub, paddingVertical: 14 },
  swipe: { alignItems: 'center' },
  caret: { fontSize: 18, color: C.ink },
  swipeText: { fontFamily: F.jpBold, fontSize: 14 },
});
