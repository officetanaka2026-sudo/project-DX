import { useState } from 'react';
import { Pressable, ScrollView, StyleSheet, Text, View } from 'react-native';
import Svg, { Circle, Line, Polyline } from 'react-native-svg';
import { router } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { spotById } from '../../lib/data';
import { useStore } from '../../lib/store';
import { C, F } from '../../lib/theme';
import { Avatar, ScoreBox, T } from '../../components/ui';

// サンプルの過去記録（2026年の月ごとの「海に行った回数」）。本番は自分の投稿から集計。
const MONTHS = [2, 1, 3, 4, 6, 7, 9, 8, 6, 5, 7, 3];
const PAST = [
  { date: '11/30', spot: '辻堂', size: 'はら〜むね', score: 8, likes: 24 },
  { date: '11/28', spot: '鵠沼', size: 'こし〜はら', score: 6, likes: 9 },
  { date: '11/23', spot: '一宮', size: 'むね〜かた', score: 9, likes: 41 },
];
const W = 320;
const H = 130;

export default function Log() {
  const insets = useSafeAreaInsets();
  const { posts, me } = useStore();
  const [w, setW] = useState(W);
  const mine = posts.filter((p) => p.user.member === me.member);
  const total = MONTHS[11] + mine.length;
  const series = [...MONTHS.slice(0, 11), total];
  const max = Math.max(...series, 1);
  const pad = 12;
  const pts = series.map((n, i) => [pad + (i * (w - pad * 2)) / 11, H - 18 - (n / max) * (H - 40)] as const);
  const mineRows = mine.map((p) => ({
    date: '今日',
    spot: spotById(p.spotId)?.name ?? '',
    size: p.sizeTo ? `${p.size}〜${p.sizeTo}` : p.size,
    score: p.score,
    likes: p.likes,
  }));

  return (
    <ScrollView style={{ flex: 1, backgroundColor: C.bg }} contentContainerStyle={{ paddingTop: insets.top + 8, paddingHorizontal: 20, paddingBottom: 24 }}>
      <View style={s.head}>
        <Text style={s.logo}>ログ</Text>
        <View style={s.invite}><T style={s.inviteText}>招待 5/5</T></View>
      </View>

      <View style={s.profile}>
        <Avatar size={56} seed={1} />
        <View style={{ marginLeft: 14, flex: 1 }}>
          <T style={s.handle}>@{me.handle}</T>
          <T style={s.sub}>#{String(me.member).padStart(4, '0')}・フォロワー {me.followers}</T>
          {!!me.bio && <T style={s.bio} numberOfLines={2}>{me.bio}</T>}
        </View>
        <Pressable onPress={() => router.push('/profile')} hitSlop={8} style={s.editBtn}>
          <T style={s.editText}>プロフィール編集</T>
        </Pressable>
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

      <T style={s.section}>2026年・月ごとの回数</T>
      <View onLayout={(e) => setW(e.nativeEvent.layout.width)} style={{ height: H }}>
        <Svg width={w} height={H}>
          {[0.25, 0.6, 1].map((r) => (
            <Line key={r} x1={0} x2={w} y1={H - 18 - r * (H - 40)} y2={H - 18 - r * (H - 40)} stroke={C.line} strokeWidth={1} />
          ))}
          <Polyline points={pts.map((p) => p.join(',')).join(' ')} fill="none" stroke={C.ink} strokeWidth={3} strokeLinejoin="round" strokeLinecap="round" />
          {pts.map(([x, y], i) => (
            <Circle key={i} cx={x} cy={y} r={i === 11 ? 6 : 3.5} fill={i === 11 ? C.lime : C.ink} stroke={i === 11 ? C.ink : 'none'} strokeWidth={2} />
          ))}
        </Svg>
        <View style={s.months} pointerEvents="none">
          {series.map((_, i) => <T key={i} style={s.month}>{i + 1}</T>)}
        </View>
      </View>

      <T style={s.section}>最近の記録</T>
      {[...mineRows, ...PAST].map((r, i) => (
        <View key={i} style={s.row}>
          <ScoreBox score={r.score} size={46} />
          <View style={{ marginLeft: 14 }}>
            <T style={s.rowTitle}>{r.date} {r.spot}</T>
            <T style={s.sub}>{r.size}・ライム {r.likes}</T>
          </View>
        </View>
      ))}
      <T style={s.note}>海に行くたびに動画を投稿すると、ここに記録が貯まります。</T>
    </ScrollView>
  );
}

const s = StyleSheet.create({
  head: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 },
  logo: { fontFamily: F.jpBlack, fontSize: 26, color: C.ink },
  invite: { borderWidth: 1.5, borderColor: C.line, borderRadius: 999, paddingHorizontal: 12, paddingVertical: 6, backgroundColor: C.card },
  inviteText: { fontFamily: F.jpBold, fontSize: 12 },
  profile: { flexDirection: 'row', alignItems: 'center', marginBottom: 18 },
  handle: { fontFamily: F.jpBlack, fontSize: 18 },
  sub: { color: C.sub, fontSize: 12, marginTop: 2 },
  bio: { color: C.ink, fontSize: 12, marginTop: 4 },
  editBtn: { minHeight: 36, paddingHorizontal: 12, borderRadius: 18, borderWidth: 1.5, borderColor: C.line, alignItems: 'center', justifyContent: 'center' },
  editText: { fontFamily: F.jpBold, fontSize: 11 },
  stats: { flexDirection: 'row', paddingVertical: 14, borderTopWidth: 1, borderBottomWidth: 1, borderColor: C.line },
  stat: { flex: 1, alignItems: 'center' },
  statNum: { fontFamily: F.numHeavy, fontSize: 28, color: C.ink },
  statJp: { fontFamily: F.jpBlack, fontSize: 22, color: C.ink, lineHeight: 40 },
  statLabel: { color: C.sub, fontSize: 11, marginTop: 2 },
  section: { color: C.sub, fontSize: 12, fontFamily: F.jpBold, marginTop: 22, marginBottom: 10 },
  months: { position: 'absolute', left: 0, right: 0, bottom: 0, flexDirection: 'row', justifyContent: 'space-between', paddingHorizontal: 6 },
  month: { color: '#9A9DA3', fontSize: 10 },
  row: { flexDirection: 'row', alignItems: 'center', paddingVertical: 10, borderBottomWidth: 1, borderBottomColor: C.line },
  rowTitle: { fontFamily: F.jpBlack, fontSize: 16 },
  note: { color: '#8A8D93', fontSize: 11, marginTop: 16 },
});
