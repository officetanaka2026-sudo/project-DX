import { useState } from 'react';
import { KeyboardAvoidingView, Platform, Pressable, StyleSheet, Text, TextInput, View } from 'react-native';
import { router } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { updateProfile, useStore } from '../lib/store';
import { C, F } from '../lib/theme';
import { Avatar, T } from '../components/ui';

export default function Profile() {
  const insets = useSafeAreaInsets();
  const { me } = useStore();
  const [handle, setHandle] = useState(me.handle);
  const [bio, setBio] = useState(me.bio);
  const save = () => {
    updateProfile({ handle, bio });
    router.back();
  };
  return (
    <KeyboardAvoidingView style={{ flex: 1, backgroundColor: C.bg }} behavior={Platform.OS === 'ios' ? 'padding' : undefined}>
      <View style={[s.wrap, { paddingTop: Math.max(insets.top, 20) + 8 }]}>
        <View style={s.head}>
          <Pressable onPress={() => router.back()} hitSlop={12}><T style={s.cancel}>キャンセル</T></Pressable>
          <T style={s.title}>プロフィール編集</T>
          <Pressable onPress={save} hitSlop={12}><T style={s.save}>保存</T></Pressable>
        </View>
        <View style={{ alignItems: 'center', marginVertical: 18 }}>
          <Avatar size={84} seed={1} />
          <T style={s.photo}>写真の変更は次のバージョンで追加します</T>
        </View>
        <T style={s.label}>ユーザー名</T>
        <TextInput value={handle} onChangeText={setHandle} autoCapitalize="none" maxLength={20} style={s.input} />
        <T style={s.label}>自己紹介（ホームポイントなど）</T>
        <TextInput value={bio} onChangeText={setBio} multiline maxLength={80} placeholder="例: 都内から週末に湘南・千葉" placeholderTextColor="#A0A3A9" style={[s.input, { minHeight: 90, textAlignVertical: 'top' }]} />
        <Text style={s.member}>会員番号 #{String(me.member).padStart(4, '0')}</Text>
      </View>
    </KeyboardAvoidingView>
  );
}

const s = StyleSheet.create({
  wrap: { flex: 1, paddingHorizontal: 20 },
  head: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between' },
  title: { fontFamily: F.jpBlack, fontSize: 16 },
  cancel: { color: C.sub, fontSize: 14 },
  save: { fontFamily: F.jpBlack, fontSize: 15, backgroundColor: C.lime, paddingHorizontal: 14, paddingVertical: 6, borderRadius: 14, overflow: 'hidden' },
  photo: { color: '#8A8D93', fontSize: 11, marginTop: 8 },
  label: { color: C.sub, fontSize: 12, fontFamily: F.jpBold, marginTop: 16, marginBottom: 8 },
  input: { backgroundColor: C.card, borderWidth: 1.5, borderColor: C.line, borderRadius: 14, paddingHorizontal: 14, paddingVertical: 12, fontFamily: F.jp, fontSize: 15, color: C.ink },
  member: { color: '#8A8D93', fontSize: 12, marginTop: 22, fontFamily: F.num },
});
