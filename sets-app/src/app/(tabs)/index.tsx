import { useMemo, useState } from 'react';
import { Pressable, ScrollView, StyleSheet, Text, View } from 'react-native';
import { router } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { AREAS, SPOTS, type Area } from '../../lib/data';
import { ago, summarize } from '../../lib/score';
import { useStore } from '../../lib/store';
import { useNow } from '../../lib/now';
import { C, F } from '../../lib/theme';
import { Chip, ScoreBox, T, tap } from '../../components/ui';
import { Sea } from '../../components/Sea';

type Tab = Area | 'fav';
type Sort = 'score' | 'new';

export default function Home() {
  const insets = useSafeAreaInsets();
  const { posts, favorites, seen } = useStore();
  const [area, setArea] = useState<Tab>('shonan');
  const [sort, setSort] = useState<Sort>('score');
  const now = useNow();

  const rows = useMemo(() => {
    const list = SPOTS.filter((s) => (area === 'fav' ? favorites.has(s.id) : s.area === area)).map((spot) => {
      const spotPosts = posts.filter((p) => p.spotId === spot.id);
      const unseen = spotPosts.some((p) => !seen.has(p.id) && now - p.createdAt < 3 * 3600 * 1000);
      return { spot, sum: summarize(spotPosts, now), unseen };
    });
    return list.sort((a, b) =>
      sort === 'score'
        ? (b.sum.score ?? -1) - (a.sum.score ?? -1) || (b.sum.latest?.createdAt ?? 0) - (a.sum.latest?.createdAt ?? 0)
        : (b.sum.latest?.createdAt ?? 0) - (a.sum.latest?.createdAt ?? 0)
    );
  }, [posts, favorites, seen, area, sort, now]);

  return (
    <ScrollView style={{ flex: 1, backgroundColor: C.bg }} contentContainerStyle={{ paddingTop: insets.top + 8, paddingBottom: 16 }}>
      <View style={s.head}>
        <Text style={s.logo}>SETS</Text>
      </View>

      <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={s.areas}>
        {AREAS.map((a) => (
          <Chip key={a.id} label={a.label} on={area === a.id} onPress={() => setArea(a.id)} />
        ))}
        <Chip label="★ お気に入り" on={area === 'fav'} onPress={() => setArea('fav')} />
      </ScrollView>

      <View style={s.sortRow}>
        {(['score', 'new'] as Sort[]).map((k) => (
          <Pressable key={k} onPress={() => { tap(); setSort(k); }} hitSlop={10} style={[s.sortBtn, sort === k && s.sortOn]}>
            <T style={[s.sortText, sort === k && { color: C.ink }]}>{k === 'score' ? '点数順' : '更新順'}</T>
          </Pressable>
        ))}
      </View>

      {rows.length === 0 && <T style={s.empty}>ポイントを開いて ★ を付けると、ここに並びます</T>}

      {rows.map(({ spot, sum, unseen }) => (
        <Pressable key={spot.id} onPress={() => { tap(); router.push(`/spot/${spot.id}`); }} style={({ pressed }) => [s.row, pressed && { backgroundColor: '#F4F5F6' }]}>
          <View style={s.thumb}>
            {sum.latest ? <Sea tone={sum.latest.tone} horizon={0.5} /> : <View style={[StyleSheet.absoluteFill, { backgroundColor: '#E6E8EA' }]} />}
            {sum.latest && (
              <View style={s.ago}>
                <Text style={s.agoText}>{ago(sum.latest.createdAt, now)}</Text>
              </View>
            )}
            {sum.latest && <Text style={s.play}>▶</Text>}
          </View>
          <View style={s.info}>
            <View style={s.nameRow}>
              {unseen && <View style={s.dot} />}
              <T style={s.name} numberOfLines={1}>{spot.name}</T>
            </View>
            <T style={s.detail} numberOfLines={1}>
              {sum.latest ? `${sum.sizeLabel}・面${sum.face ?? '–'}` : '投稿なし'}
            </T>
            <T style={s.count}>{sum.count > 0 ? `1時間で${sum.count}人が投稿` : '直近1時間の投稿なし'}</T>
          </View>
          <ScoreBox score={sum.score} size={58} />
        </Pressable>
      ))}

      <T style={s.note}>点数は、直近1時間の投稿者の点数の平均（10点満点）です。混雑は点数に入れていません。</T>
    </ScrollView>
  );
}

const s = StyleSheet.create({
  head: { paddingHorizontal: 20, marginBottom: 14 },
  logo: { fontFamily: F.logo, fontSize: 26, letterSpacing: -0.5, color: C.ink },
  areas: { paddingHorizontal: 20, gap: 8, marginBottom: 6 },
  sortRow: { flexDirection: 'row', gap: 18, paddingHorizontal: 20, marginTop: 14, borderBottomWidth: 1, borderBottomColor: C.line },
  sortBtn: { paddingVertical: 10, borderBottomWidth: 3, borderBottomColor: 'transparent', marginBottom: -1 },
  sortOn: { borderBottomColor: C.lime },
  sortText: { fontFamily: F.jpBold, fontSize: 13, color: '#8A8D93' },
  row: { flexDirection: 'row', alignItems: 'center', paddingHorizontal: 20, paddingVertical: 12, borderBottomWidth: 1, borderBottomColor: C.line },
  thumb: { width: 86, height: 86, borderRadius: 18, overflow: 'hidden', backgroundColor: '#E6E8EA' },
  ago: { position: 'absolute', left: 6, bottom: 6, backgroundColor: 'rgba(0,0,0,0.55)', borderRadius: 8, paddingHorizontal: 6, paddingVertical: 2 },
  agoText: { color: '#fff', fontFamily: F.jpBold, fontSize: 10 },
  play: { position: 'absolute', right: 7, top: 6, color: '#fff', fontSize: 10, opacity: 0.9 },
  info: { flex: 1, marginHorizontal: 12 },
  nameRow: { flexDirection: 'row', alignItems: 'center', gap: 6 },
  dot: { width: 9, height: 9, borderRadius: 5, backgroundColor: '#2BBF5A' },
  name: { fontFamily: F.jpBlack, fontSize: 18 },
  detail: { color: C.ink, fontSize: 14, marginTop: 3, fontFamily: F.jpMed },
  count: { color: C.sub, fontSize: 12, marginTop: 3 },
  empty: { color: C.sub, textAlign: 'center', marginTop: 40 },
  note: { color: '#8A8D93', fontSize: 11, paddingHorizontal: 20, marginTop: 18, lineHeight: 17 },
});
