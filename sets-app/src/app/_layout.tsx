import { Stack } from 'expo-router';
import { StatusBar } from 'expo-status-bar';
import { useFonts } from 'expo-font';
import { Figtree_800ExtraBold, Figtree_900Black } from '@expo-google-fonts/figtree';
import { Unbounded_800ExtraBold, Unbounded_900Black } from '@expo-google-fonts/unbounded';
import { NotoSansJP_400Regular, NotoSansJP_500Medium, NotoSansJP_700Bold, NotoSansJP_900Black } from '@expo-google-fonts/noto-sans-jp';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { View } from 'react-native';
import { C } from '../lib/theme';

export default function RootLayout() {
  const [loaded] = useFonts({
    Figtree_800ExtraBold,
    Figtree_900Black,
    Unbounded_800ExtraBold,
    Unbounded_900Black,
    NotoSansJP_400Regular,
    NotoSansJP_500Medium,
    NotoSansJP_700Bold,
    NotoSansJP_900Black,
  });
  if (!loaded) return <View style={{ flex: 1, backgroundColor: C.bg }} />;
  return (
    <SafeAreaProvider>
      <StatusBar style="dark" />
      <Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: C.bg } }}>
        <Stack.Screen name="(tabs)" />
        <Stack.Screen name="spot/[id]" />
        <Stack.Screen name="profile" options={{ presentation: 'modal' }} />
      </Stack>
    </SafeAreaProvider>
  );
}
