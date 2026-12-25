import { useEffect, useState } from 'react';

// 「◯分前」を自動で更新するため、30秒ごとに現在時刻を進める。
export function useNow(intervalMs = 30000) {
  const [now, setNow] = useState(() => Date.now());
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), intervalMs);
    return () => clearInterval(t);
  }, [intervalMs]);
  return now;
}
