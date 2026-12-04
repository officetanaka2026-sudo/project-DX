import { Slot, router, usePathname } from 'expo-router';
import { Pressable, StyleSheet, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { C, F } from '../../lib/theme';
import { tap } from '../../components/ui';

const TABS = [
  { href: '/', label: '波情報', icon: '▢' },
  { href: '/live', label: 'LIVE', icon: '◯' },
  { href: '/post', label: '', icon: '+' },
  { href: '/log', label: '記録', icon: '◯' },
] as const;

export default function TabsLayout() {
  const path = usePathname();
  const insets = useSafeAreaInsets();
  const dark = path === '/live';
  return (
    <View style={{ flex: 1, backgroundColor: dark ? '#0E1318' : C.bg }}>
      <View style={{ flex: 1 }}>
        <Slot />
      </View>
      <View style={[s.bar, { paddingBottom: Math.max(insets.bottom, 10), backgroundColor: dark ? '#0E1318' : C.card, borderTopColor: dark ? '#1E262D' : C.line }]}>
        {TABS.map((t) => {
          const on = path === t.href;
          if (t.href === '/post') {
            return (
              <Pressable key={t.href} accessibilityLabel="投稿する" onPress={() => { tap(); router.replace('/post'); }} style={s.item}>
                <View style={[s.plus, { backgroundColor: dark ? '#fff' : C.ink }]}>
                  <Text style={[s.plusText, { color: dark ? C.ink : C.lime }]}>+</Text>
                </View>
              </Pressable>
            );
          }
          const col = dark ? (on ? '#fff' : '#7D868E') : on ? C.ink : '#9A9DA3';
          return (
            <Pressable key={t.href} onPress={() => { tap(); router.replace(t.href); }} style={s.item}>
              <Text style={[s.icon, { color: col }]}>{t.icon}</Text>
              <Text style={[s.label, { color: col }]}>{t.label}</Text>
            </Pressable>
          );
        })}
      </View>
    </View>
  );
}

const s = StyleSheet.create({
  bar: { flexDirection: 'row', borderTopWidth: StyleSheet.hairlineWidth, paddingTop: 8 },
  item: { flex: 1, alignItems: 'center', justifyContent: 'center', minHeight: 48 },
  icon: { fontSize: 20, lineHeight: 24, fontWeight: '700' },
  label: { fontFamily: F.jpBold, fontSize: 10, marginTop: 2 },
  plus: { width: 54, height: 54, borderRadius: 27, alignItems: 'center', justifyContent: 'center', marginTop: -6 },
  plusText: { fontFamily: F.num, fontSize: 28, lineHeight: 32 },
});
