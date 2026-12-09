import { useMemo, useState } from 'react';
import { Pressable, ScrollView, StyleSheet, Text, View } from 'react-native';
import { router } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { AREAS, SPOTS, type Area } from '../../lib/data';
import { ago, distanceKm, distLabel, summarize } from '../../lib/score';
import { useStore } from '../../lib/store';
import { useMyLocation } from '../../lib/location';
import { useNow } from '../../lib/now';
import { C, F } from '../../lib/theme';
import { Chip, ScoreBox, T, tap } from '../../components/ui';
import { Sea } from '../../components/Sea';

type Tab = Area | 'fav';
type Sort = 'score' | 'new';

export default function Home() {
  const insets = useSafeAreaInsets();
  const { posts, favorites } = useStore();
  const { pos } = useMyLocation();
  const [area, setArea] = useState<Tab>('shonan');
  const [sort, setSort] = useState<Sort>('score');
  const now = useNow();

  const rows = useMemo(() => {
    const list = SPOTS.filter((s) => (area === 'fav' ? favorites.has(s.id) : s.area === area)).map((spot) => ({
      spot,
      sum: summarize(posts.filter((p) => p.spotId === spot.id), now),
      km: distanceKm(pos, spot),
    }));
    return list.sort((a, b) =>
      sort === 'score'
        ? (b.sum.score ?? -1) - (a.sum.score ?? -1) || (b.sum.latest?.createdAt ?? 0) - (a.sum.latest?.createdAt ?? 0)
        : (b.sum.latest?.createdAt ?? 0) - (a.sum.latest?.createdAt ?? 0)
    );
  }, [posts, favorites, area, sort, pos, now]);

  const best = [...rows].sort((a, b) => (b.sum.score ?? -1) - (a.sum.score ?? -1))[0];
  const nearest = [...rows].sort((a, b) => a.km - b.km)[0];

  return (
    <ScrollView style={{ flex: 1, backgroundColor: C.bg }} contentContainerStyle={{ paddingTop: insets.top + 8, paddingBottom: 24 }}>
      <View style={s.head}>
        <Text style={s.logo}>SETS</Text>
        <Pressable onPress={() => router.replace('/log')} hitSlop={10} style={s.round}><Text style={s.roundText}>#0001</Text></Pressable>
      </View>

      <ScrollView horizontal showsHorizontalScrollIndicator={false} contentContainerStyle={s.areas}>
        {AREAS.map((a) => (
          <Chip key={a.id} label={a.label} on={area === a.id} onPress={() => setArea(a.id)} />
        ))}
        <Chip label="★" on={area === 'fav'} onPress={() => setArea('fav')} />
      </ScrollView>

      {best && best.sum.score != null && (
        <Pressable onPress={() => { tap(); router.push(`/spot/${best.spot.id}`); }} style={s.hero}>
          <Sea tone={0.3} horizon={0.4} />
          <View style={[s.heroBadge, { backgroundColor: best.sum.score >= 8 ? C.lime : '#FFFFFF' }]}>
            <Text style={s.heroNum}>{best.sum.score}</Text>
          </View>
          <View style={s.heroText}>
            <T style={s.heroKicker}>今いちばん良い</T>
            <T style={s.heroTitle} numberOfLines={1}>{best.spot.name}・{best.sum.sizeLabel}</T>
            <T style={s.heroSub}>{best.sum.latest ? ago(best.sum.latest.createdAt, now) : ''}・{best.sum.recent.length}人が投稿</T>
          </View>
        </Pressable>
      )}

      {nearest && nearest.km < 30 && (
        <Pressable onPress={() => router.push(`/spot/${nearest.spot.id}`)} style={s.near}>
          <T style={s.nearText}>📍 近く：{nearest.spot.name}（{distLabel(nearest.km)}）</T>
          <T style={s.nearLink}>見る ›</T>
        </Pressable>
      )}

      <View style={s.sortRow}>
        {(['score', 'new'] as Sort[]).map((k) => (
          <Pressable key={k} onPress={() => { tap(); setSort(k); }} hitSlop={10} style={[s.sortBtn, sort === k && s.sortOn]}>
            <T style={[s.sortText, sort === k && { color: C.ink }]}>{k === 'score' ? '点数順' : '更新順'}</T>
          </Pressable>
        ))}
      </View>

      {rows.length === 0 && <T style={s.empty}>★を付けたポイントがここに並びます</T>}

      {rows.map(({ spot, sum }) => (
        <Pressable key={spot.id} onPress={() => { tap(); router.push(`/spot/${spot.id}`); }} style={({ pressed }) => [s.row, pressed && { backgroundColor: '#F1F1F3' }]}>
          <ScoreBox score={sum.score} size={48} word />
          <View style={{ flex: 1, marginLeft: 14 }}>
            <T style={s.name}>{spot.name}</T>
            <T style={s.detail} numberOfLines={1}>
              {sum.sizeLabel}{sum.face ? `・面${sum.face}` : ''}
            </T>
          </View>
          <View style={{ alignItems: 'flex-end' }}>
            {sum.latest && now - sum.latest.createdAt < 15 * 60000 && <View style={s.dot} />}
            <T style={s.time}>{sum.latest ? ago(sum.latest.createdAt, now) : '–'}</T>
          </View>
        </Pressable>
      ))}

      <T style={s.note}>点数は直近1時間の投稿（サイズ・面・混雑・🤙）から10点満点で自動計算しています。</T>
    </ScrollView>
  );
}

const s = StyleSheet.create({
  head: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', paddingHorizontal: 20, marginBottom: 14 },
  logo: { fontFamily: F.logo, fontSize: 26, letterSpacing: -0.5, color: C.ink },
  areas: { paddingHorizontal: 20, gap: 8, marginBottom: 16 },
  hero: { marginHorizontal: 16, height: 190, borderRadius: 24, overflow: 'hidden', justifyContent: 'flex-end' },
  heroBadge: { position: 'absolute', top: 12, right: 12, borderRadius: 16, paddingHorizontal: 16, paddingVertical: 4 },
  heroNum: { fontFamily: F.numHeavy, fontSize: 48, lineHeight: 58, color: C.ink },
  heroText: { padding: 16 },
  heroKicker: { color: '#fff', fontSize: 11, fontFamily: F.jpBold },
  heroTitle: { color: '#fff', fontSize: 22, fontFamily: F.jpBlack, marginTop: 2, textShadowColor: 'rgba(0,0,0,0.35)', textShadowRadius: 8 },
  heroSub: { color: '#fff', fontSize: 12, marginTop: 2 },
  round: { height: 34, paddingHorizontal: 12, borderRadius: 17, borderWidth: 1.5, borderColor: C.line, alignItems: 'center', justifyContent: 'center' },
  roundText: { fontFamily: F.num, fontSize: 11, color: C.ink },
  near: { marginHorizontal: 16, marginTop: 10, paddingHorizontal: 16, minHeight: 44, borderRadius: 14, backgroundColor: C.card, borderWidth: 1, borderColor: C.line, flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between' },
  nearText: { fontSize: 13, fontFamily: F.jpMed },
  nearLink: { fontSize: 13, fontFamily: F.jpBold },
  sortRow: { flexDirection: 'row', gap: 18, paddingHorizontal: 20, marginTop: 22, marginBottom: 4, borderBottomWidth: 1, borderBottomColor: C.line },
  sortBtn: { paddingVertical: 10, borderBottomWidth: 2, borderBottomColor: 'transparent', marginBottom: -1 },
  sortOn: { borderBottomColor: C.lime },
  sortText: { fontFamily: F.jpBold, fontSize: 13, color: '#8A8D93' },
  row: { flexDirection: 'row', alignItems: 'center', paddingHorizontal: 20, paddingVertical: 14, borderBottomWidth: 1, borderBottomColor: C.line },
  name: { fontFamily: F.jpBlack, fontSize: 18 },
  detail: { color: C.sub, fontSize: 13, marginTop: 2 },
  time: { color: C.sub, fontSize: 12, fontFamily: F.jpMed },
  dot: { width: 7, height: 7, borderRadius: 4, backgroundColor: '#2BBF5A', marginBottom: 4 },
  empty: { color: C.sub, textAlign: 'center', marginTop: 40 },
  note: { color: '#8A8D93', fontSize: 11, paddingHorizontal: 20, marginTop: 18, lineHeight: 17 },
});
