import { useSyncExternalStore } from 'react';
import { FOLLOWING, ME, SEED_POSTS, type Post, type User } from './data';

// 試作用のメモリ上ストア。アプリを閉じると自分の投稿は消える。
let posts: Post[] = SEED_POSTS;
let following = new Set(FOLLOWING);
let favorites = new Set<string>(['tsujido']);
let seen = new Set<string>();
let me: User & { bio: string } = { ...ME, bio: '' };
let version = 0;
const listeners = new Set<() => void>();
const emit = () => {
  version++;
  listeners.forEach((l) => l());
};
const subscribe = (l: () => void) => {
  listeners.add(l);
  return () => listeners.delete(l);
};

export function useStore() {
  useSyncExternalStore(subscribe, () => version, () => version);
  return { posts, following, favorites, seen, me };
}

export function addPost(p: Omit<Post, 'id' | 'user' | 'createdAt' | 'likes' | 'tone'>) {
  seen = new Set(seen).add(`me-${Date.now()}`);
  const post: Post = { ...p, id: `me-${Date.now()}`, user: me, createdAt: Date.now(), likes: 0, tone: Math.random() };
  posts = [post, ...posts];
  emit();
  return post;
}

export function toggleLike(id: string) {
  posts = posts.map((p) => (p.id === id ? { ...p, liked: !p.liked, likes: p.likes + (p.liked ? -1 : 1) } : p));
  emit();
}

export function toggleFavorite(spotId: string) {
  favorites = new Set(favorites);
  if (favorites.has(spotId)) favorites.delete(spotId);
  else favorites.add(spotId);
  emit();
}

export function toggleFollow(handle: string) {
  following = new Set(following);
  if (following.has(handle)) following.delete(handle);
  else following.add(handle);
  emit();
}

// 動画を見たら「見た」印を付ける（見ていない動画があるポイントに緑の点が出る）
export function markSeen(id: string) {
  if (seen.has(id)) return;
  seen = new Set(seen);
  seen.add(id);
  emit();
}

export function updateProfile(next: { handle: string; bio: string }) {
  me = { ...me, handle: next.handle.trim() || me.handle, bio: next.bio };
  emit();
}
