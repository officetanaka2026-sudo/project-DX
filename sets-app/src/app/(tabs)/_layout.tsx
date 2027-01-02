import { Slot, router, usePathname } from 'expo-router';
import { Pressable, StyleSheet, Text, View } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { C, F } from '../../lib/theme';
import { tap } from '../../components/ui';

const TABS = [
  { href: '/', label: '波情報', icon: '▢' },
  { href: '/videos', label: '動画', icon: '◯' },
  { href: '/post', label: '', icon: '+' },
  { href: '/log', label: 'ログ', icon: '◯' },
] as const;

export default function TabsLayout() {
  const path = usePathname();
  const insets = useSafeAreaInsets();
  const dark = path === '/videos';
  return (
    <View style={{ flex: 1, backgroundColor: dark ? '#0E1318' : C.bg }}>
      <View style={{ flex: 1 }}>
        <Slot />
      </View>
      <View style={{ paddingHorizontal: 12, paddingBottom: Math.max(insets.bottom, 10), paddingTop: 6, backgroundColor: dark ? '#0E1318' : C.bg }}>
      <View style={[s.bar, { backgroundColor: dark ? '#1A2228' : C.card }]}>
        {TABS.map((t) => {
          const on = path === t.href;
          if (t.href === '/post') {
            return (
              <Pressable key={t.href} accessibilityLabel="投稿する" onPress={() => { tap(); router.replace('/post'); }} style={s.item}>
                <View style={[s.plus, { backgroundColor: C.lime }]}>
                  <Text style={[s.plusText, { color: C.ink }]}>+</Text>
                </View>
              </Pressable>
            );
          }
          const col = dark ? (on ? '#fff' : '#7D868E') : on ? C.ink : '#8A8D93';
          return (
            <Pressable key={t.href} onPress={() => { tap(); router.replace(t.href); }} style={s.item}>
              <View style={[s.pillItem, on && { backgroundColor: dark ? '#2A343C' : C.limeSoft }]}>
                <Text style={[s.icon, { color: col }]}>{t.icon}</Text>
                <Text style={[s.label, { color: col }]}>{t.label}</Text>
              </View>
            </Pressable>
          );
        })}
      </View>
      </View>
    </View>
  );
}

const s = StyleSheet.create({
  bar: { flexDirection: 'row', borderRadius: 32, paddingVertical: 6, paddingHorizontal: 6, shadowColor: '#000', shadowOpacity: 0.16, shadowRadius: 14, shadowOffset: { width: 0, height: 4 }, elevation: 8 },
  item: { flex: 1, alignItems: 'center', justifyContent: 'center', minHeight: 52 },
  pillItem: { alignItems: 'center', paddingHorizontal: 14, paddingVertical: 5, borderRadius: 22 },
  icon: { fontSize: 20, lineHeight: 24, fontWeight: '700' },
  label: { fontFamily: F.jpBold, fontSize: 10, marginTop: 2 },
  plus: { width: 48, height: 48, borderRadius: 24, alignItems: 'center', justifyContent: 'center', marginTop: 0 },
  plusText: { fontFamily: F.num, fontSize: 28, lineHeight: 32 },
});
