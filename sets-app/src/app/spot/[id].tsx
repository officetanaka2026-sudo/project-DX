import { Pressable, StyleSheet, Text, View } from 'react-native';
import { router, useLocalSearchParams } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { spotById } from '../../lib/data';
import { summarize } from '../../lib/score';
import { toggleFavorite, useStore } from '../../lib/store';
import { C, F } from '../../lib/theme';
import { Reel } from '../../components/Reel';
import { ScoreBox, T, tap } from '../../components/ui';

// ポイントを開くと、最初から動画が流れる（要約はトップに出ているので省く）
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

  return (
    <View style={{ flex: 1, backgroundColor: '#0E1318' }}>
      <Reel posts={spotPosts} empty={<Text style={s.empty}>まだ投稿がありません。最初の1本を投稿しよう</Text>} />
      <View style={[s.top, { paddingTop: insets.top + 8 }]} pointerEvents="box-none">
        <Pressable onPress={back} hitSlop={12} style={s.circle}><Text style={s.back}>‹</Text></Pressable>
        <View style={s.title}>
          <ScoreBox score={sum.score} size={34} />
          <Text style={s.name}>{spot.name}</Text>
        </View>
        <Pressable onPress={() => { tap(); toggleFavorite(spot.id); }} hitSlop={10} style={[s.circle, fav && { backgroundColor: C.lime }]}>
          <Text style={{ color: C.ink, fontSize: 18 }}>{fav ? '★' : '☆'}</Text>
        </Pressable>
      </View>
    </View>
  );
}

const s = StyleSheet.create({
  top: { position: 'absolute', left: 0, right: 0, top: 0, flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', paddingHorizontal: 14 },
  circle: { width: 40, height: 40, borderRadius: 20, backgroundColor: '#fff', alignItems: 'center', justifyContent: 'center' },
  back: { fontSize: 28, color: C.ink, lineHeight: 32, marginTop: -2 },
  title: { flexDirection: 'row', alignItems: 'center', gap: 8, backgroundColor: 'rgba(255,255,255,0.92)', borderRadius: 22, paddingLeft: 5, paddingRight: 16, height: 44 },
  name: { fontFamily: F.jpBlack, fontSize: 17, color: C.ink },
  empty: { color: '#fff', textAlign: 'center', marginTop: 200, fontFamily: F.jpBold },
});
