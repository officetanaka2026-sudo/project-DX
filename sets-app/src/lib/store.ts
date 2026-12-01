import { useSyncExternalStore } from 'react';
import { FOLLOWING, ME, SEED_POSTS, type Post } from './data';

// 試作用のメモリ上ストア。アプリを閉じると自分の投稿は消える。
let posts: Post[] = SEED_POSTS;
let following = new Set(FOLLOWING);
let favorites = new Set<string>(['tsujido']);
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
  return { posts, following, favorites };
}

export function addPost(p: Omit<Post, 'id' | 'user' | 'createdAt' | 'likes' | 'tone'>) {
  const post: Post = { ...p, id: `me-${Date.now()}`, user: ME, createdAt: Date.now(), likes: 0, tone: Math.random() };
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
