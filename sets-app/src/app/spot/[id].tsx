import { Pressable, StyleSheet, Text, View } from 'react-native';
import { router, useLocalSearchParams } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { spotById } from '../../lib/data';
import { summarize } from '../../lib/score';
import { toggleFavorite, useStore } from '../../lib/store';
import { C, F } from '../../lib/theme';
import { Reel } from '../../components/Reel';
import { Sea } from '../../components/Sea';
import { ScoreBox, T, tap } from '../../components/ui';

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

  const header = () => (
    <View style={[s.card, { paddingTop: insets.top + 8 }]}>
      <View style={s.top}>
        <Pressable onPress={back} hitSlop={12} style={s.backBtn}><Text style={s.back}>‹</Text></Pressable>
        <T style={s.title}>{spot.name}</T>
        <Pressable onPress={() => { tap(); toggleFavorite(spot.id); }} hitSlop={10} style={[s.star, fav && { backgroundColor: C.ink }]}>
          <Text style={{ color: fav ? C.lime : C.ink, fontSize: 16 }}>★</Text>
        </Pressable>
      </View>

      <View style={s.scoreRow}>
        <ScoreBox score={sum.score} size={112} />
        <View style={{ marginLeft: 18 }}>
          <T style={s.word}>{sum.word}</T>
          <T style={s.small}>10点満点</T>
          <T style={s.small}>直近1時間・{sum.recent.length}投稿</T>
        </View>
      </View>

      <View style={s.grid}>
        {[
          ['サイズ', sum.sizeLabel],
          ['面', sum.face ?? '–'],
          ['混雑', sum.crowd ?? '–'],
          ['風', spot.wind],
        ].map(([k, v]) => (
          <View key={k} style={s.cell}>
            <T style={s.k}>{k}</T>
            <T style={s.v}>{v}</T>
          </View>
        ))}
      </View>

      <View style={s.outlook}>
        <T style={s.outlookText}>この先　<T style={{ fontFamily: F.jpBold }}>{spot.outlook}</T></T>
      </View>

      <View style={s.thumbs}>
        {spotPosts.slice(0, 3).map((p) => (
          <View key={p.id} style={s.thumb}><Sea tone={p.tone} horizon={0.5} /></View>
        ))}
        {spotPosts.length === 0 && <T style={s.small}>まだ投稿がありません。最初の1本を投稿しよう</T>}
      </View>

      <View style={{ flex: 1 }} />
      {spotPosts.length > 0 && (
        <View style={s.swipe}>
          <Text style={s.caret}>︿</Text>
          <T style={s.swipeText}>上にスワイプで動画を見る（{spotPosts.length}本）</T>
        </View>
      )}
    </View>
  );

  return (
    <View style={{ flex: 1, backgroundColor: C.bg }}>
      <Reel posts={spotPosts} header={header} />
    </View>
  );
}

const s = StyleSheet.create({
  card: { flex: 1, backgroundColor: C.bg, paddingHorizontal: 20, paddingBottom: 24 },
  top: { flexDirection: 'row', alignItems: 'center', marginBottom: 18 },
  backBtn: { width: 36, height: 44, justifyContent: 'center' },
  back: { fontSize: 34, color: C.ink, lineHeight: 38 },
  title: { flex: 1, fontFamily: F.jpBlack, fontSize: 22 },
  star: { width: 40, height: 40, borderRadius: 20, borderWidth: 1, borderColor: C.line, alignItems: 'center', justifyContent: 'center', backgroundColor: C.card },
  scoreRow: { flexDirection: 'row', alignItems: 'center', paddingBottom: 20, borderBottomWidth: 1, borderBottomColor: C.line },
  word: { fontFamily: F.jpBlack, fontSize: 30, marginBottom: 4 },
  small: { color: C.sub, fontSize: 13 },
  grid: { flexDirection: 'row', flexWrap: 'wrap', paddingVertical: 10, borderBottomWidth: 1, borderBottomColor: C.line },
  cell: { width: '50%', paddingVertical: 10 },
  k: { color: C.sub, fontSize: 12 },
  v: { fontFamily: F.jpBlack, fontSize: 20, marginTop: 2 },
  outlook: { paddingVertical: 14 },
  outlookText: { fontSize: 14, color: C.sub },
  thumbs: { flexDirection: 'row', gap: 6 },
  thumb: { flex: 1, aspectRatio: 0.9, maxHeight: 130, borderRadius: 10, overflow: 'hidden', backgroundColor: C.chip },
  swipe: { alignItems: 'center' },
  caret: { fontSize: 18, color: C.ink },
  swipeText: { fontFamily: F.jpBold, fontSize: 14 },
});
