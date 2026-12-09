import { useEffect, useMemo, useRef, useState } from 'react';
import { KeyboardAvoidingView, Platform, Pressable, ScrollView, StyleSheet, Text, TextInput, View } from 'react-native';
import { CameraView, useCameraPermissions, useMicrophonePermissions } from 'expo-camera';
import { useVideoPlayer, VideoView } from 'expo-video';
import { router } from 'expo-router';
import * as Haptics from 'expo-haptics';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { CROWDS, FACES, SIZES, SPOTS, type Crowd, type Face, type Size } from '../../lib/data';
import { distanceKm, distLabel } from '../../lib/score';
import { addPost } from '../../lib/store';
import { useMyLocation } from '../../lib/location';
import { C, F } from '../../lib/theme';
import { Chip, T } from '../../components/ui';
import { Sea } from '../../components/Sea';

const MIN_SEC = 5; // これより短い動画は波が分からないので撮り直し
const MAX_SEC = 60; // セット間隔（波が来る周期）を待てるよう最大60秒
const SCORES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

function Preview({ uri }: { uri: string }) {
  const player = useVideoPlayer(uri, (p) => { p.loop = true; p.muted = true; p.play(); });
  return <VideoView player={player} style={StyleSheet.absoluteFill} contentFit="cover" nativeControls={false} />;
}

export default function PostScreen() {
  const insets = useSafeAreaInsets();
  const cam = useRef<CameraView>(null);
  const [camPerm, reqCam] = useCameraPermissions();
  const [micPerm, reqMic] = useMicrophonePermissions();
  const [recording, setRecording] = useState(false);
  const [sec, setSec] = useState(0);
  const [uri, setUri] = useState<string | undefined>();
  const { pos, real } = useMyLocation();

  const nearby = useMemo(() => SPOTS.map((s) => ({ s, km: distanceKm(pos, s) })).sort((a, b) => a.km - b.km).slice(0, 3), [pos]);
  const [spotId, setSpotId] = useState<string | undefined>();
  const [showAll, setShowAll] = useState(false);
  const chosen = spotId ?? nearby[0]?.s.id;
  const [size, setSize] = useState<Size>('はら');
  const [face, setFace] = useState<Face>('きれい');
  const [crowd, setCrowd] = useState<Crowd>('普通');
  const [title, setTitle] = useState('');
  const [score, setScore] = useState(7);
  const [details, setDetails] = useState('');
  const [tooShort, setTooShort] = useState(false);

  useEffect(() => {
    if (!recording) return;
    const t = setInterval(() => setSec((x) => x + 1), 1000);
    return () => clearInterval(t);
  }, [recording]);

  const canCamera = Platform.OS !== 'web';
  const granted = camPerm?.granted && micPerm?.granted;

  const record = async () => {
    if (!cam.current) return;
    if (recording) {
      cam.current.stopRecording();
      return;
    }
    Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Medium).catch(() => {});
    setSec(0);
    setTooShort(false);
    setRecording(true);
    const startedAt = Date.now();
    try {
      const res = await cam.current.recordAsync({ maxDuration: MAX_SEC });
      if (res?.uri) {
        if (Date.now() - startedAt < MIN_SEC * 1000) setTooShort(true);
        else setUri(res.uri);
      }
    } finally {
      setRecording(false);
    }
  };

  const submit = () => {
    if (!chosen) return;
    Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success).catch(() => {});
    addPost({ spotId: chosen, size, face, crowd, text: title.trim(), score, details: details.trim(), videoUri: uri });
    setUri(undefined);
    setTitle('');
    setDetails('');
    router.push(`/spot/${chosen}`);
  };

  const spots = showAll ? SPOTS.map((s) => ({ s, km: distanceKm(pos, s) })) : nearby;

  return (
    <KeyboardAvoidingView style={{ flex: 1 }} behavior={Platform.OS === 'ios' ? 'padding' : undefined}>
    <ScrollView style={{ flex: 1, backgroundColor: C.bg }} contentContainerStyle={{ paddingTop: insets.top + 8, paddingHorizontal: 16, paddingBottom: 24 }} keyboardShouldPersistTaps="handled">
      <View style={s.camBox}>
        {uri ? (
          <Preview uri={uri} />
        ) : canCamera && granted ? (
          <CameraView ref={cam} style={StyleSheet.absoluteFill} mode="video" facing="back" />
        ) : (
          <Sea tone={0.4} />
        )}

        {!uri && canCamera && !granted && (
          <View style={s.permBox}>
            <T style={s.permText}>波を撮るためにカメラとマイクを使います</T>
            <Pressable style={s.permBtn} onPress={async () => { await reqCam(); await reqMic(); }}>
              <T style={s.permBtnText}>カメラを許可する</T>
            </Pressable>
          </View>
        )}
        {!canCamera && !uri && (
          <View style={s.permBox}><T style={s.permText}>パソコン版の確認画面ではカメラは使えません（iPhoneで撮影できます）</T></View>
        )}

        <View style={s.badge}>
          <View style={[s.recDot, recording && { backgroundColor: '#FF3B30' }]} />
          <Text style={s.badgeText}>{Math.floor(sec / 60)}:{String(sec % 60).padStart(2, '0')} / 1:00</Text>
        </View>
        {uri && (
          <Pressable style={s.retake} onPress={() => { setUri(undefined); setSec(0); }}>
            <T style={s.retakeText}>撮り直す</T>
          </Pressable>
        )}
        {!uri && canCamera && granted && (
          <Pressable onPress={record} style={s.shutterWrap} accessibilityLabel={recording ? '撮影を止める' : '撮影する'}>
            <View style={[s.shutter, recording && s.shutterRec]} />
          </Pressable>
        )}
      </View>

      {tooShort && <T style={s.warn}>{MIN_SEC}秒より短い動画は使えません。もう少し長く撮ってください。</T>}
      <T style={s.label}>一言タイトル</T>
      <TextInput value={title} onChangeText={setTitle} maxLength={30} placeholder="例: 少しザワついてきた／早くみんなで入ろう" placeholderTextColor="#A0A3A9" style={s.input} />

      <T style={s.label}>ポイント{real ? '（現在地から自動）' : '（近い順・「その他」で手動）'}</T>
      <View style={s.wrap}>
        {spots.map(({ s: sp, km }) => (
          <Chip key={sp.id} label={`${sp.name}・${distLabel(km)}`} on={chosen === sp.id} onPress={() => setSpotId(sp.id)} />
        ))}
        {!showAll && <Chip label="その他" onPress={() => setShowAll(true)} />}
      </View>

      <T style={s.label}>点数（10点満点・あなたの評価）</T>
      <View style={s.wrap}>
        {SCORES.map((x) => <Chip key={x} label={String(x)} on={score === x} onPress={() => setScore(x)} style={s.numChip} />)}
      </View>

      <T style={s.label}>サイズ</T>
      <View style={s.wrap}>
        {SIZES.map((x) => <Chip key={x} label={x} on={size === x} onPress={() => setSize(x)} style={s.sizeChip} />)}
      </View>

      <T style={s.label}>面</T>
      <View style={s.wrap}>
        {FACES.map((x) => <Chip key={x} label={x} on={face === x} onPress={() => setFace(x)} />)}
      </View>

      <T style={s.label}>混雑</T>
      <View style={s.wrap}>
        {CROWDS.map((x) => <Chip key={x} label={x} on={crowd === x} onPress={() => setCrowd(x)} />)}
      </View>

      <T style={s.label}>詳細（任意・点数には入りません）</T>
      <TextInput value={details} onChangeText={setDetails} multiline placeholder={'セット間隔・波数・うねりの方向・波質・今後の予想など、自由に書けます'} placeholderTextColor="#A0A3A9" style={[s.input, { minHeight: 92, textAlignVertical: 'top' }]} />

      <Pressable onPress={submit} style={({ pressed }) => [s.submit, pressed && { opacity: 0.85 }]}>
        <T style={s.submitText}>{uri ? '投稿する' : '動画なしで投稿する（試作）'}</T>
      </Pressable>
      <T style={s.hint}>撮る → タップで選ぶ → 投稿。{MIN_SEC}〜{MAX_SEC}秒。混雑は表示のみで、点数には入りません。</T>
    </ScrollView>
    </KeyboardAvoidingView>
  );
}

const s = StyleSheet.create({
  camBox: { height: 300, borderRadius: 20, overflow: 'hidden', backgroundColor: '#1C2329' },
  permBox: { position: 'absolute', top: 0, left: 0, right: 0, bottom: 0, alignItems: 'center', justifyContent: 'center', padding: 24, backgroundColor: 'rgba(10,14,18,0.45)' },
  permText: { color: '#fff', fontFamily: F.jpBold, fontSize: 14, textAlign: 'center', marginBottom: 12 },
  permBtn: { backgroundColor: '#fff', borderRadius: 999, paddingHorizontal: 20, minHeight: 44, justifyContent: 'center' },
  permBtnText: { fontFamily: F.jpBold },
  badge: { position: 'absolute', top: 12, left: 12, flexDirection: 'row', alignItems: 'center', gap: 6, backgroundColor: 'rgba(0,0,0,0.55)', borderRadius: 999, paddingHorizontal: 10, paddingVertical: 5 },
  recDot: { width: 8, height: 8, borderRadius: 4, backgroundColor: '#fff' },
  badgeText: { color: '#fff', fontFamily: F.num, fontSize: 11 },
  retake: { position: 'absolute', top: 10, right: 10, backgroundColor: '#fff', borderRadius: 999, paddingHorizontal: 12, minHeight: 32, justifyContent: 'center' },
  retakeText: { fontFamily: F.jpBold, fontSize: 12 },
  shutterWrap: { position: 'absolute', bottom: 16, alignSelf: 'center', width: 72, height: 72, borderRadius: 36, borderWidth: 4, borderColor: '#fff', alignItems: 'center', justifyContent: 'center' },
  shutter: { width: 54, height: 54, borderRadius: 27, backgroundColor: '#FF3B30' },
  shutterRec: { width: 28, height: 28, borderRadius: 6 },
  label: { color: C.sub, fontSize: 12, fontFamily: F.jpBold, marginTop: 18, marginBottom: 8 },
  wrap: { flexDirection: 'row', flexWrap: 'wrap', gap: 8 },
  sizeChip: { minWidth: 52 },
  numChip: { minWidth: 44 },
  input: { backgroundColor: C.card, borderWidth: 1.5, borderColor: C.line, borderRadius: 14, paddingHorizontal: 14, paddingVertical: 12, fontFamily: F.jp, fontSize: 15, color: C.ink },
  warn: { color: '#D4361F', fontFamily: F.jpBold, fontSize: 13, marginTop: 12 },
  submit: { marginTop: 24, backgroundColor: C.lime, borderRadius: 16, minHeight: 56, alignItems: 'center', justifyContent: 'center' },
  submitText: { color: C.ink, fontFamily: F.jpBlack, fontSize: 17 },
  hint: { color: '#8A8D93', fontSize: 11, textAlign: 'center', marginTop: 10 },
});
