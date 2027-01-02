import { useEffect, useState } from 'react';
import * as Location from 'expo-location';

export type LatLng = { lat: number; lng: number };
// 位置情報が取れないとき（許可なし・パソコンでの確認）は辻堂付近として扱う。
export const FALLBACK: LatLng = { lat: 35.3218, lng: 139.4446 };

export function useMyLocation() {
  const [pos, setPos] = useState<LatLng | null>(null);
  const [real, setReal] = useState(false);
  useEffect(() => {
    let alive = true;
    (async () => {
      try {
        const { status } = await Location.requestForegroundPermissionsAsync();
        if (status !== 'granted') throw new Error('denied');
        const last = await Location.getLastKnownPositionAsync();
        if (last && alive) { setPos({ lat: last.coords.latitude, lng: last.coords.longitude }); setReal(true); }
        const cur = await Location.getCurrentPositionAsync({ accuracy: Location.Accuracy.Balanced });
        if (alive) { setPos({ lat: cur.coords.latitude, lng: cur.coords.longitude }); setReal(true); }
      } catch {
        if (alive) setPos(FALLBACK);
      }
    })();
    return () => { alive = false; };
  }, []);
  return { pos: pos ?? FALLBACK, real };
}
