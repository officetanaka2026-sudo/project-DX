import { StyleSheet, View } from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';

// 動画がないサンプル投稿の代わりに表示する「海っぽい」背景。
// 空 → 水平線の白い光 → 海の濃い色、のグラデーションで作る。
function mix(a: string, b: string, t: number) {
  const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
  const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
  return `rgb(${pa.map((v, i) => Math.round(v + (pb[i] - v) * t)).join(',')})`;
}

export function Sea({ tone = 0.5, horizon = 0.42 }: { tone?: number; horizon?: number }) {
  const skyTop = mix('#B9C6CF', '#8E9DA9', tone);
  const skyLow = mix('#DCE3E8', '#C3CCD3', tone);
  const seaTop = mix('#7F95A4', '#667C8B', tone);
  const deep = mix('#2E4556', '#16222B', tone);
  return (
    <View style={[StyleSheet.absoluteFill, { overflow: 'hidden' }]}>
      <LinearGradient
        style={StyleSheet.absoluteFill}
        colors={[skyTop, skyLow, '#FFFFFF', seaTop, deep]}
        locations={[0, horizon - 0.02, horizon, horizon + 0.03, 1]}
      />
      <View style={{ position: 'absolute', left: 0, right: 0, top: `${(horizon + 0.07) * 100}%`, height: 2, backgroundColor: 'rgba(255,255,255,0.35)' }} />
      <View style={{ position: 'absolute', left: '-10%', right: '20%', top: `${(horizon + 0.16) * 100}%`, height: 3, backgroundColor: 'rgba(255,255,255,0.22)' }} />
      <View style={{ position: 'absolute', left: '15%', right: '-10%', top: `${(horizon + 0.27) * 100}%`, height: 4, backgroundColor: 'rgba(255,255,255,0.16)' }} />
    </View>
  );
}
