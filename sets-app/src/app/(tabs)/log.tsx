import { ScrollView, StyleSheet, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { ME, spotById } from '../../lib/data';
import { postScore } from '../../lib/score';
import { useStore } from '../../lib/store';
import { C, F } from '../../lib/theme';
import { Avatar, ScoreBox, T } from '../../components/ui';

// サンプルの過去記録（月ごとの回数）。本番は自分の投稿から集計。
const MONTHS = [2, 1, 3, 4, 6, 7, 9, 8, 6, 5, 7, 3];
const PAST = [
  { date: '11/30', spot: '辻堂', size: 'はら〜むね', score: 8, likes: 24 },
  { date: '11/28', spot: '鵠沼', size: 'こし〜はら', score: 6, likes: 9 },
  { date: '11/23', spot: '一宮', size: 'むね〜かた', score: 9, likes: 41 },
];

export default function Log() {
  const insets = useSafeAreaInsets();
  const { posts } = useStore();
  const mine = posts.filter((p) => p.user.member === ME.member);
  const total = MONTHS[11] + mine.length;
  const max = Math.max(...MONTHS.slice(0, 11), total);
  const mineRows = mine.map((p) => ({
    date: '今日',
    spot: spotById(p.spotId)?.name ?? '',
    size: p.sizeTo ? `${p.size}〜${p.sizeTo}` : p.size,
    score: Math.max(1, Math.min(10, Math.round(postScore(p)))),
    likes: p.likes,
  }));

  return (
    <ScrollView style={{ flex: 1, backgroundColor: C.bg }} contentContainerStyle={{ paddingTop: insets.top + 8, paddingHorizontal: 20, paddingBottom: 24 }}>
      <View style={s.head}>
        <Text style={s.logo}>LOG</Text>
        <View style={s.invite}><T style={s.inviteText}>招待 5/5</T></View>
      </View>

      <View style={s.profile}>
        <Avatar size={56} seed={1} />
        <View style={{ marginLeft: 14 }}>
          <T style={s.handle}>@{ME.handle}</T>
          <T style={s.sub}>フォロワー {ME.followers}・🤙 412</T>
        </View>
      </View>

      <View style={s.member}>
        <T style={s.memberKicker}>MEMBER</T>
        <View style={s.memberRow}>
          <Text style={s.memberNum}>#{String(ME.member).padStart(4, '0')}</Text>
          <Text style={s.memberBrand}>SETS</Text>
        </View>
      </View>

      <View style={s.stats}>
        {[
          [String(total), '今月の回数'],
          ['鵠沼', '一番行った'],
          ['9', '今月の最高点'],
        ].map(([v, k]) => (
          <View key={k} style={s.stat}>
            <Text style={/^\d+$/.test(v) ? s.statNum : s.statJp}>{v}</Text>
            <T style={s.statLabel}>{k}</T>
          </View>
        ))}
      </View>

      <T style={s.section}>2026・月ごとの回数</T>
      <View style={s.chart}>
        {[...MONTHS.slice(0, 11), total].map((n, i) => (
          <View key={i} style={{ flex: 1, alignItems: 'center' }}>
            <View style={{ width: '70%', height: 8 + (n / max) * 80, borderRadius: 3, backgroundColor: i === 11 ? C.ink : '#DCDDE0' }} />
            <T style={s.month}>{i + 1}</T>
          </View>
        ))}
      </View>

      <T style={s.section}>最近の記録</T>
      {[...mineRows, ...PAST].map((r, i) => (
        <View key={i} style={s.row}>
          <ScoreBox score={r.score} size={44} word />
          <View style={{ marginLeft: 14 }}>
            <T style={s.rowTitle}>{r.date} {r.spot}</T>
            <T style={s.sub}>{r.size}・🤙 {r.likes}</T>
          </View>
        </View>
      ))}
    </ScrollView>
  );
}

const s = StyleSheet.create({
  head: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 },
  logo: { fontFamily: F.logo, fontSize: 26, color: C.ink },
  invite: { borderWidth: 1, borderColor: C.line, borderRadius: 999, paddingHorizontal: 12, paddingVertical: 6, backgroundColor: C.card },
  inviteText: { fontFamily: F.jpBold, fontSize: 12 },
  profile: { flexDirection: 'row', alignItems: 'center', marginBottom: 16 },
  handle: { fontFamily: F.jpBlack, fontSize: 18 },
  sub: { color: C.sub, fontSize: 12, marginTop: 2 },
  member: { backgroundColor: C.ink, borderRadius: 18, padding: 18 },
  memberKicker: { color: '#C9CACD', fontSize: 10, fontFamily: F.jpBold, letterSpacing: 1 },
  memberRow: { flexDirection: 'row', alignItems: 'flex-end', justifyContent: 'space-between' },
  memberNum: { fontFamily: F.numHeavy, fontSize: 42, color: C.lime, lineHeight: 50 },
  memberBrand: { fontFamily: F.logo, fontSize: 14, color: '#fff', marginBottom: 8 },
  stats: { flexDirection: 'row', marginTop: 18, paddingBottom: 16, borderBottomWidth: 1, borderBottomColor: C.line },
  stat: { flex: 1, alignItems: 'center' },
  statNum: { fontFamily: F.numHeavy, fontSize: 26, color: C.ink },
  statJp: { fontFamily: F.jpBlack, fontSize: 22, color: C.ink, lineHeight: 34 },
  statLabel: { color: C.sub, fontSize: 11, marginTop: 2 },
  section: { color: C.sub, fontSize: 12, fontFamily: F.jpBold, marginTop: 20, marginBottom: 10 },
  chart: { flexDirection: 'row', alignItems: 'flex-end', height: 110 },
  month: { color: '#9A9DA3', fontSize: 9, marginTop: 4 },
  row: { flexDirection: 'row', alignItems: 'center', paddingVertical: 10, borderBottomWidth: 1, borderBottomColor: C.line },
  rowTitle: { fontFamily: F.jpBlack, fontSize: 16 },
});
