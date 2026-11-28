import { Share, getPlatformOS, getTossAppVersion } from '@apps-in-toss/web-framework';
export function ogImageUrl(): string {
  const value = import.meta.env.VITE_OG_IMAGE_URL || '';
  try { if (new URL(value).protocol === 'https:') return value; } catch { /* Missing or malformed configuration is reported by the share action. */ }
  throw new Error('invalid OG image configuration');
}
export function supportsOg(version: string, os: 'ios' | 'android'): boolean {
  if (!/^\d+\.\d+\.\d+$/.test(version)) return false;
  const actual = version.split('.').map(Number), minimum = [5, os === 'ios' ? 239 : 240, 0];
  for (let i = 0; i < 3; i++) if (actual[i] !== minimum[i]) return actual[i] > minimum[i];
  return true;
}
export function invitationPath(appName: string, room: string): string {
  if (!/^[a-z][a-z0-9-]*$/.test(appName) || !/^[ABCDEFGHJKMNPQRSTUVWXYZ23456789]{10}$/.test(room)) throw new Error('invalid share configuration');
  return `intoss://${appName}/?room=${encodeURIComponent(room)}`;
}
export async function shareRoom(appName: string, room: string): Promise<'update' | 'shared'> {
  let supported = false;
  try { supported = supportsOg(getTossAppVersion(), getPlatformOS()); } catch { /* Treat unknown app versions as unsupported. */ }
  if (!supported) return 'update';
  const path = invitationPath(appName, room);
  const link = await Share.createLink({ path, ogImageUrl: ogImageUrl() });
  await Share.sendMessage({ message: link });
  return 'shared';
}
