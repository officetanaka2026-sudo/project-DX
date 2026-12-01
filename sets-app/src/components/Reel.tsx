import { memo, useCallback, useEffect, useState, type ReactElement } from 'react';
import { FlatList, Pressable, StyleSheet, Text, View } from 'react-native';
import { useVideoPlayer, VideoView } from 'expo-video';
import { router } from 'expo-router';
import type { Post } from '../lib/data';
import { spotById } from '../lib/data';
import { ago } from '../lib/score';
import { toggleLike } from '../lib/store';
import { C, F } from '../lib/theme';
import { Sea } from './Sea';
import { Avatar, tap } from './ui';

type Item = { kind: 'post'; post: Post } | { kind: 'head'; key: string };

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

const PostCard = memo(function PostCard({ post, active, near, height, showSpot }: { post: Post; active: boolean; near: boolean; height: number; showSpot: boolean }) {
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
          <Text style={s.member}>#{String(post.user.member).padStart(4, '0')}</Text>
        </View>
        {showSpot && spot ? (
          <Text style={s.spot}>{spot.name}・{ago(post.createdAt)}</Text>
        ) : (
          <Text style={s.when}>{ago(post.createdAt)}</Text>
        )}
        {!!post.text && <Text style={s.text}>{post.text}</Text>}
        <View style={s.tags}>
          {[size, post.face, post.crowd].map((t) => (
            <View key={t} style={s.tag}><Text style={s.tagText}>{t}</Text></View>
          ))}
          {!post.videoUri && <View style={[s.tag, { backgroundColor: 'rgba(255,255,255,0.22)' }]}><Text style={[s.tagText, { color: '#fff' }]}>サンプル</Text></View>}
        </View>
      </View>
      <View style={s.side}>
        <Pressable onPress={() => { tap(); toggleLike(post.id); }} style={s.sideBtn} hitSlop={8}>
          <View style={[s.round, post.liked && { backgroundColor: C.lime }]}><Text style={{ fontSize: 24 }}>🤙</Text></View>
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

export function Reel({ posts, header, showSpot = false, empty }: { posts: Post[]; header?: (h: number) => ReactElement; showSpot?: boolean; empty?: ReactElement }) {
  const [h, setH] = useState(0);
  const [active, setActive] = useState(0);
  const items: Item[] = [...(header ? [{ kind: 'head' as const, key: 'head' }] : []), ...posts.map((post) => ({ kind: 'post' as const, post }))];
  const onViewable = useCallback(({ viewableItems }: { viewableItems: { index?: number | null }[] }) => {
    const v = viewableItems[0];
    if (v?.index != null) setActive(v.index);
  }, []);
  const render = useCallback(
    ({ item, index }: { item: Item; index: number }) =>
      item.kind === 'head' ? (
        <View style={{ height: h }}>{header?.(h)}</View>
      ) : (
        // 見ている動画と前後1本だけ読み込む（次の動画を先読みしてサクサクに）
        <PostCard post={item.post} active={index === active} near={Math.abs(index - active) <= 1} height={h} showSpot={showSpot} />
      ),
    [h, active, header, showSpot]
  );
  return (
    <View style={{ flex: 1 }} onLayout={(e) => setH(e.nativeEvent.layout.height)}>
      {h > 0 && (posts.length || header ? (
        <FlatList
          data={items}
          keyExtractor={(it) => (it.kind === 'head' ? it.key : it.post.id)}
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
    </View>
  );
}

const s = StyleSheet.create({
  shade: { position: 'absolute', left: 0, right: 0, bottom: 0, height: '40%', backgroundColor: 'rgba(8,14,20,0.25)' },
  meta: { position: 'absolute', left: 18, right: 90, bottom: 28 },
  userRow: { flexDirection: 'row', alignItems: 'center', gap: 8, marginBottom: 8 },
  handle: { fontFamily: F.jpBold, color: '#fff', fontSize: 15 },
  member: { fontFamily: F.num, color: 'rgba(255,255,255,0.75)', fontSize: 11 },
  spot: { fontFamily: F.jpBlack, color: '#fff', fontSize: 20, marginBottom: 4 },
  when: { fontFamily: F.jpMed, color: 'rgba(255,255,255,0.85)', fontSize: 13, marginBottom: 4 },
  text: { fontFamily: F.jpMed, color: '#fff', fontSize: 15, lineHeight: 22, marginBottom: 10 },
  tags: { flexDirection: 'row', flexWrap: 'wrap', gap: 6 },
  tag: { backgroundColor: '#fff', borderRadius: 8, paddingHorizontal: 9, paddingVertical: 4 },
  tagText: { fontFamily: F.jpBold, fontSize: 12, color: C.ink },
  side: { position: 'absolute', right: 14, bottom: 34, alignItems: 'center', gap: 18 },
  sideBtn: { alignItems: 'center', gap: 4 },
  round: { width: 52, height: 52, borderRadius: 26, backgroundColor: 'rgba(255,255,255,0.2)', alignItems: 'center', justifyContent: 'center' },
  sideText: { fontFamily: F.jpBold, color: '#fff', fontSize: 11 },
});
