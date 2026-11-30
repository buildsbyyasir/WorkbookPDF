export const transitions: Record<string, string> = {
  "generate": "generating",
  "mark_ready": "ready",
  "publish": "published",
  "archive": "archived"
};
export function resolveAction(action: string): string {
  const next = transitions[action];
  if (!next) throw new Error(`Unsupported workflow action: ${action}`);
  return next;
}
