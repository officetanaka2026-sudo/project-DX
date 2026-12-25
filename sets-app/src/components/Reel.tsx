import { memo, useCallback, useEffect, useState, type ReactElement } from 'react';
import { FlatList, Modal, Pressable, ScrollView, StyleSheet, Text, View } from 'react-native';
import { useVideoPlayer, VideoView } from 'expo-video';
import { router } from 'expo-router';
import type { Post } from '../lib/data';
import { spotById } from '../lib/data';
import { ago } from '../lib/score';
import { markSeen, toggleLike } from '../lib/store';
import { C, F } from '../lib/theme';
import { Sea } from './Sea';
import { Avatar, LimeIcon, ScoreBox, tap } from './ui';

function Video({ uri, active }: { uri: string; active: boolean }) {
  const player = useVideoPlayer(uri, (p) => {
    p.loop = true;
    p.muted = true; // 既定は消音（周りに音を出さない）
  });
  useEffect(() => {
    if (active) player.play();
    else player.pause();
  }, [active, player]);
  return <VideoView player={player} style={StyleSheet.absoluteFill} contentFit="cover" nativeControls={false} />;
}

const PostCard = memo(function PostCard({ post, active, near, height, showSpot, onDetail }: { post: Post; active: boolean; near: boolean; height: number; showSpot: boolean; onDetail: (p: Post) => void }) {
  const spot = spotById(post.spotId);
  const size = post.sizeTo ? `${post.size}〜${post.sizeTo}` : post.size;
  return (
    <View style={{ height, backgroundColor: '#111' }}>
      {post.videoUri && near ? <Video uri={post.videoUri} active={active} /> : <Sea tone={post.tone} />}
      <View style={s.shade} />
      <View style={s.meta}>
        <View style={s.userRow}>
          <Avatar size={30} seed={post.user.member} />
          <Text style={s.handle}>@{post.user.handle}</Text>
          <Text style={s.when}>{ago(post.createdAt)}</Text>
        </View>
        {showSpot && spot && <Text style={s.spot}>{spot.name}</Text>}
        {!!post.text && <Text style={s.text}>{post.text}</Text>}
        <View style={s.tags}>
          <View style={[s.tag, { backgroundColor: post.score >= 8 ? C.lime : '#fff' }]}><Text style={[s.tagText, { fontFamily: F.num }]}>{post.score}</Text></View>
          {[size, post.face, post.crowd].map((t) => (
            <View key={t} style={s.tag}><Text style={s.tagText}>{t}</Text></View>
          ))}
          <Pressable onPress={() => { tap(); onDetail(post); }} hitSlop={8} style={[s.tag, s.detailBtn]}><Text style={[s.tagText, { color: '#fff' }]}>詳細 ›</Text></Pressable>
        </View>
      </View>
      <View style={s.side}>
        <Pressable onPress={() => { tap(); toggleLike(post.id); }} style={s.sideBtn} hitSlop={8}>
          <View style={s.round}><LimeIcon size={32} on={post.liked} /></View>
          <Text style={s.sideText}>{post.likes}</Text>
        </Pressable>
        {showSpot && spot && (
          <Pressable onPress={() => router.push(`/spot/${spot.id}`)} style={s.sideBtn} hitSlop={8}>
            <View style={s.round}><Text style={{ fontSize: 20, color: '#fff' }}>⌖</Text></View>
            <Text style={s.sideText}>ポイント</Text>
          </Pressable>
        )}
      </View>
    </View>
  );
});

function Detail({ post, onClose }: { post: Post | null; onClose: () => void }) {
  if (!post) return null;
  const spot = spotById(post.spotId);
  const size = post.sizeTo ? `${post.size}〜${post.sizeTo}` : post.size;
  return (
    <Modal visible transparent animationType="slide" onRequestClose={onClose}>
      <Pressable style={s.backdrop} onPress={onClose} />
      <View style={s.sheet}>
        <View style={s.grab} />
        <View style={s.sheetHead}>
          <ScoreBox score={post.score} size={52} />
          <View style={{ marginLeft: 14, flex: 1 }}>
            <Text style={s.sheetTitle}>{post.text || spot?.name}</Text>
            <Text style={s.sheetSub}>{spot?.name}・@{post.user.handle}・{ago(post.createdAt)}</Text>
          </View>
        </View>
        <View style={s.grid}>
          {[['サイズ', size], ['面', post.face], ['混雑', post.crowd]].map(([k, v]) => (
            <View key={k} style={{ flex: 1 }}>
              <Text style={s.k}>{k}</Text>
              <Text style={s.v}>{v}</Text>
            </View>
          ))}
        </View>
        <Text style={[s.k, { marginTop: 14 }]}>詳細</Text>
        <ScrollView style={{ maxHeight: 190 }}>
          <Text style={s.detailText}>{post.details?.trim() || '詳細の記入はありません'}</Text>
        </ScrollView>
        <Text style={s.future}>潮見表・ポイントガイド・天気予報は今後追加します</Text>
      </View>
    </Modal>
  );
}

export function Reel({ posts, showSpot = false, empty }: { posts: Post[]; showSpot?: boolean; empty?: ReactElement }) {
  const [h, setH] = useState(0);
  const [active, setActive] = useState(0);
  const [detail, setDetail] = useState<Post | null>(null);
  const onViewable = useCallback(({ viewableItems }: { viewableItems: { index?: number | null }[] }) => {
    const v = viewableItems[0];
    if (v?.index != null) setActive(v.index);
  }, []);
  const activeId = posts[active]?.id;
  useEffect(() => {
    if (activeId) markSeen(activeId);
  }, [activeId]);
  const render = useCallback(
    ({ item, index }: { item: Post; index: number }) => (
      // 見ている動画と前後1本だけ読み込む（次の動画を先読みしてサクサクに）
      <PostCard post={item} active={index === active} near={Math.abs(index - active) <= 1} height={h} showSpot={showSpot} onDetail={setDetail} />
    ),
    [h, active, showSpot]
  );
  return (
    <View style={{ flex: 1 }} onLayout={(e) => setH(e.nativeEvent.layout.height)}>
      {h > 0 && (posts.length ? (
        <FlatList
          data={posts}
          keyExtractor={(it) => it.id}
          renderItem={render}
          pagingEnabled
          showsVerticalScrollIndicator={false}
          getItemLayout={(_, i) => ({ length: h, offset: h * i, index: i })}
          onViewableItemsChanged={onViewable}
          viewabilityConfig={{ itemVisiblePercentThreshold: 60 }}
          windowSize={3}
          initialNumToRender={2}
          maxToRenderPerBatch={2}
          decelerationRate="fast"
        />
      ) : (
        empty ?? null
      ))}
      <Detail post={detail} onClose={() => setDetail(null)} />
    </View>
  );
}

const s = StyleSheet.create({
  shade: { position: 'absolute', left: 0, right: 0, bottom: 0, height: '42%', backgroundColor: 'rgba(8,14,20,0.28)' },
  meta: { position: 'absolute', left: 18, right: 90, bottom: 28 },
  userRow: { flexDirection: 'row', alignItems: 'center', gap: 8, marginBottom: 8 },
  handle: { fontFamily: F.jpBold, color: '#fff', fontSize: 15 },
  when: { fontFamily: F.jpMed, color: 'rgba(255,255,255,0.8)', fontSize: 12 },
  spot: { fontFamily: F.jpBlack, color: '#fff', fontSize: 20, marginBottom: 4 },
  text: { fontFamily: F.jpBold, color: '#fff', fontSize: 17, lineHeight: 24, marginBottom: 10 },
  tags: { flexDirection: 'row', flexWrap: 'wrap', gap: 6 },
  tag: { backgroundColor: '#fff', borderRadius: 8, paddingHorizontal: 9, paddingVertical: 4, minHeight: 26, justifyContent: 'center' },
  detailBtn: { backgroundColor: 'rgba(255,255,255,0.22)' },
  tagText: { fontFamily: F.jpBold, fontSize: 12, color: C.ink },
  side: { position: 'absolute', right: 14, bottom: 34, alignItems: 'center', gap: 18 },
  sideBtn: { alignItems: 'center', gap: 4 },
  round: { width: 52, height: 52, borderRadius: 26, backgroundColor: 'rgba(255,255,255,0.2)', alignItems: 'center', justifyContent: 'center' },
  sideText: { fontFamily: F.jpBold, color: '#fff', fontSize: 11 },
  backdrop: { flex: 1, backgroundColor: 'rgba(0,0,0,0.4)' },
  sheet: { backgroundColor: '#fff', borderTopLeftRadius: 28, borderTopRightRadius: 28, padding: 20, paddingBottom: 34 },
  grab: { alignSelf: 'center', width: 40, height: 4, borderRadius: 2, backgroundColor: C.line, marginBottom: 14 },
  sheetHead: { flexDirection: 'row', alignItems: 'center' },
  sheetTitle: { fontFamily: F.jpBlack, fontSize: 18, color: C.ink },
  sheetSub: { fontFamily: F.jp, fontSize: 12, color: C.sub, marginTop: 2 },
  grid: { flexDirection: 'row', marginTop: 16, paddingTop: 14, borderTopWidth: 1, borderTopColor: C.line },
  k: { fontFamily: F.jpMed, fontSize: 12, color: C.sub },
  v: { fontFamily: F.jpBlack, fontSize: 18, color: C.ink, marginTop: 2 },
  detailText: { fontFamily: F.jp, fontSize: 14, lineHeight: 22, color: C.ink, marginTop: 6 },
  future: { fontFamily: F.jp, fontSize: 11, color: '#8A8D93', marginTop: 14 },
});
