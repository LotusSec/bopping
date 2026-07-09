// BOPPING — TypeScript Type Definitions
// Used for any TypeScript integrations, web dashboards, or API wrappers

// ──────────────────────────────────────────────
//  OSINT
// ──────────────────────────────────────────────

export interface UsernameResult {
  platform: string;
  url: string;
}

export interface UsernameTrackerReport {
  username: string;
  found: UsernameResult[];
  scannedAt: string;
}

export interface EmailRepDetails {
  blacklisted: boolean;
  malicious_activity: boolean;
  spam: boolean;
  data_breach: boolean;
  first_seen?: string;
  last_seen?: string;
}

export interface EmailRepResponse {
  email: string;
  reputation: "high" | "medium" | "low" | "none";
  suspicious: boolean;
  references: number;
  details: EmailRepDetails;
}

export interface HibpBreach {
  Name: string;
  Domain: string;
  BreachDate: string;
  AddedDate: string;
  PwnCount: number;
  Description: string;
  DataClasses: string[];
  IsVerified: boolean;
  IsFabricated: boolean;
  IsSensitive: boolean;
}

export interface EmailTrackerReport {
  email: string;
  emailrep?: EmailRepResponse;
  breaches?: HibpBreach[];
}

export interface IpLookupResult {
  ip: string;
  city: string;
  region: string;
  country: string;
  country_code: string;
  latitude: string | number;
  longitude: string | number;
  timezone: string;
  isp: string;
  org: string;
  asn: string;
  hostname: string;
  proxy: boolean;
  mobile: boolean;
  hosting: boolean;
}

// ──────────────────────────────────────────────
//  NETWORK
// ──────────────────────────────────────────────

export interface OpenPort {
  port: number;
  service: string;
}

export interface PortScanReport {
  target: string;
  open_ports: OpenPort[];
}

export interface SqlFinding {
  param: string;
  payload: string;
  url: string;
}

export interface SqlScanReport {
  target: string;
  findings: SqlFinding[];
}

export interface SslInfo {
  issuer: string;
  subject: string;
  expires: string;
  days_left: number;
}

export interface WebsiteInfoReport {
  url: string;
  status_code: number;
  content_type: string;
  technologies: string[];
  dns: Record<string, string>;
  ssl?: SslInfo;
}

// ──────────────────────────────────────────────
//  DISCORD WEBHOOK
// ──────────────────────────────────────────────

export interface DiscordWebhook {
  id: string;
  type: number;
  guild_id?: string;
  channel_id: string;
  name: string;
  avatar?: string;
  token: string;
  application_id?: string;
  url: string;
}

// ──────────────────────────────────────────────
//  ROBLOX
// ──────────────────────────────────────────────

export interface RobloxUser {
  id: number;
  name: string;
  displayName: string;
  description?: string;
  created: string;
  isBanned: boolean;
  friendsCount?: number;
  avatarUrl?: string;
}

export interface RobloxPlace {
  placeId: number;
  name: string;
  description?: string;
  universeId: number;
  visits: number;
  maxPlayers: number;
  url: string;
  builder: string;
}

// ──────────────────────────────────────────────
//  UTILITIES
// ──────────────────────────────────────────────

export interface HashSet {
  input: string;
  md5: string;
  sha1: string;
  sha256: string;
  sha512: string;
  sha3_256: string;
  base64: string;
}

export interface DarkWebLink {
  name: string;
  url: string;
}

export type DarkWebCategory = Record<string, DarkWebLink[]>;

// ──────────────────────────────────────────────
//  GENERIC
// ──────────────────────────────────────────────

export interface BoppingResult<T = unknown> {
  module: string;
  timestamp: string;
  data: T;
}
