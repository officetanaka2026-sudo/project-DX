import { Pressable, StyleSheet, Text, View, type TextProps, type ViewStyle, type StyleProp } from 'react-native';
import * as Haptics from 'expo-haptics';
import { C, F, TAP } from '../lib/theme';

export function T({ style, ...p }: TextProps) {
  return <Text {...p} style={[{ fontFamily: F.jp, color: C.ink }, style]} />;
}

export function tap() {
  Haptics.selectionAsync().catch(() => {});
}

// 点数の四角。8点以上だけライムで塗る（それ以外は薄いグレー）。日本語の説明文字は付けない。
export function ScoreBox({ score, size = 44 }: { score: number | null; size?: number }) {
  const good = score != null && score >= 8;
  const label = score == null ? '–' : String(score);
  return (
    <View style={{ minWidth: size, height: size, paddingHorizontal: size * 0.16, borderRadius: size * 0.3, backgroundColor: good ? C.lime : '#EEF0F2', alignItems: 'center', justifyContent: 'center' }}>
      <Text style={{ fontFamily: F.numHeavy, fontSize: size * 0.5, lineHeight: size * 0.64, color: C.ink }}>{label}</Text>
    </View>
  );
}

// いいねの印：ライムの輪切り（手のマークの代わり）
export function LimeIcon({ size = 26, on }: { size?: number; on?: boolean }) {
  const r = size / 2;
  return (
    <View style={{ width: size, height: size, borderRadius: r, backgroundColor: on ? '#7DC21B' : '#9AD62A', alignItems: 'center', justifyContent: 'center', borderWidth: size * 0.08, borderColor: on ? C.ink : '#FFFFFF' }}>
      <View style={{ width: size * 0.72, height: size * 0.72, borderRadius: size * 0.36, backgroundColor: C.lime, alignItems: 'center', justifyContent: 'center' }}>
        {[0, 60, 120].map((deg) => (
          <View key={deg} style={{ position: 'absolute', width: size * 0.62, height: size * 0.05, backgroundColor: '#E9FA9B', transform: [{ rotate: `${deg}deg` }] }} />
        ))}
      </View>
    </View>
  );
}

export function Chip({ label, on, onPress, dark, style }: { label: string; on?: boolean; onPress?: () => void; dark?: boolean; style?: StyleProp<ViewStyle> }) {
  return (
    <Pressable
      onPress={() => { tap(); onPress?.(); }}
      hitSlop={6}
      style={[
        s.chip,
        dark ? { backgroundColor: 'rgba(255,255,255,0.16)' } : { backgroundColor: C.card, borderColor: C.line, borderWidth: 1.5 },
        on && (dark ? { backgroundColor: '#FFFFFF' } : { backgroundColor: C.limeSoft, borderColor: C.lime }),
        style,
      ]}
    >
      <Text style={[s.chipText, { color: dark ? '#FFFFFF' : C.ink }, on && { color: C.ink }]}>{label}</Text>
    </Pressable>
  );
}

export function Avatar({ size = 28, seed = 0 }: { size?: number; seed?: number }) {
  const tones = ['#D9DADD', '#C8CDD2', '#E1DED8', '#CFD6D9'];
  return <View style={{ width: size, height: size, borderRadius: size / 2, backgroundColor: tones[seed % tones.length], borderWidth: 1.5, borderColor: '#FFFFFF' }} />;
}

const s = StyleSheet.create({
  chip: { minHeight: 36, paddingHorizontal: 14, borderRadius: 999, alignItems: 'center', justifyContent: 'center' },
  chipText: { fontFamily: F.jpBold, fontSize: 13 },
});

export const styles = StyleSheet.create({
  tapMin: { minHeight: TAP, minWidth: TAP, alignItems: 'center', justifyContent: 'center' },
});
