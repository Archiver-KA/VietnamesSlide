// ============================================================================
// Shared TypeScript types — đồng bộ với 02_database_schema.txt (Prisma)
// Tệp này chứa các interface/auth/payment/progress chưa có trong
// 03_node_graph_and_slide_schema.txt, nhằm tránh phình to file schema chính.
// ============================================================================

// ---------------------------------------------------------------------------
// Enum types (đồng bộ với Prisma enum)
// ---------------------------------------------------------------------------

export type SourceLang = "JA" | "KO" | "EN";

export type Dialect = "NORTHERN" | "SOUTHERN";

export type CefrLevel = "PRE_A1" | "A1" | "A2" | "B1" | "B2" | "C1" | "C2";

// Canonical six-tone identity for tone definitions and visualizer examples.
// This is distinct from VocabItem.tonePattern, which stores word-level phonetic metadata.
export type VietnameseToneId =
  | "NGANG"
  | "HUYEN"
  | "SAC"
  | "HOI"
  | "NGA"
  | "NANG";

export type AccessTier = "FREE" | "PRO";

export type SubscriptionStatus = "ACTIVE" | "PAST_DUE" | "CANCELED" | "EXPIRED";

export type SlideType =
  | "IntroSceneSlide"
  | "ToneVisualizerSlide"
  | "PronounMapSlide"
  | "SentenceBuilderSlide"
  | "SummaryScoreSlide";

// Prisma Json type (dùng cho titleJson, descriptionJson, contentJson, meaningJson, payloadJson, hotspotsJson)
export type Json =
  | string
  | number
  | boolean
  | null
  | Json[]
  | { [key: string]: Json };

// ---------------------------------------------------------------------------
// LocalizedText (đã định nghĩa trong 03_node_graph_and_slide_schema.txt;
// preserve lại ở đây để các interface dưới đây có thể tự-hữu)
// ---------------------------------------------------------------------------

export interface LocalizedText {
  en: string;
  ja: string;
  ko: string;
}

// ---------------------------------------------------------------------------
// 1. AUTHENTICATION & USER PROFILE (Better Auth + Google OAuth)
// ---------------------------------------------------------------------------

export interface User {
  id: string;                 // cuid()
  email: string;
  name?: string | null;
  image?: string | null;
  emailVerified: boolean;     // default false
  nativeLang: SourceLang;     // default EN
  targetDialect: Dialect;     // default NORTHERN
  xpTotal: number;            // default 0
  streakDays: number;         // default 0
  lastActiveAt: Date | null;
  createdAt: Date;
  updatedAt: Date;

  // Relations (biểu diễn bằng ID string để tránh circular dependency)
  accounts: string[];         // Account[]
  sessions: string[];         // Session[]
  nodeProgress: string[];     // UserNodeProgress[]
  vocabCards: string[];       // UserVocabCard[]
  subscription?: string | null; // SubscriptionEntitlement? (1-1)
  arcPurchases: string[];     // ArcPurchase[]
}

export interface Account {
  id: string;                 // cuid()
  userId: string;
  accountId: string;
  providerId: string;         // "google"
  accessToken?: string | null;
  refreshToken?: string | null;
  expiresAt?: Date | null;
  createdAt: Date;
  updatedAt: Date;

  user: string;               // userId
  // @@unique([providerId, accountId])
}

export interface Session {
  id: string;                 // cuid()
  userId: string;
  token: string;              // @unique
  expiresAt: Date;
  ipAddress?: string | null;
  userAgent?: string | null;
  createdAt: Date;
  updatedAt: Date;

  user: string;               // userId
}

// ---------------------------------------------------------------------------
// 2. TRAVEL NODE GRAPH & SLIDE-AS-CODE CURRICULUM
// ---------------------------------------------------------------------------

export interface StoryArc {
  id: string;                 // @id (vd: "arc_coffee_journey")
  slug: string;               // @unique
  titleJson: Json;            // { en: "...", ja: "...", ko: "..." }
  descriptionJson: Json;
  creemProductId?: string | null; // Product ID trên Creem nếu bán đứt cả tuyến
  isPublished: boolean;       // default false
  sortOrder: number;          // default 0

  nodes: string[];            // MapNode[]
  arcPurchases: string[];     // ArcPurchase[]
}

export interface UserNodeProgress {
  id: string;                 // cuid()
  userId: string;
  nodeId: string;
  bestScore: number;          // default 0
  bestScorePct: number;       // default 0, 0 - 100
  isPassed: boolean;          // default false (cached snapshot)
  attempts: number;           // default 0
  unlockedAt: Date;           // default now()
  completedAt?: Date | null;

  user: string;               // userId
  node: string;               // nodeId
  // @@unique([userId, nodeId])
}

// ---------------------------------------------------------------------------
// 3. VOCABULARY & FSRS SPACED REPETITION
// ---------------------------------------------------------------------------

export interface VocabItem {
  id: string;                 // @id (vd: "voc_caphe_suada")
  wordVi: string;
  ipa: string;
  tonePattern: string;
  cefrLevel: CefrLevel;
  meaningJson: Json;          // { en: "...", ja: "...", ko: "..." }
  audioUrl: string;           // URL trên Cloudflare R2
  assetId?: string | null;    // Mapping tới Vector Asset
  // Node khai sinh từ vựng này. Mỗi vocab chỉ được gắn vào duy nhất 1 node khai sinh
  // (quy tắc blueprint #2).
  introducedInNodeId?: string | null; // MapNode.id khai sinh vocab này

  userCards: string[];        // UserVocabCard[]
}

export interface UserVocabCard {
  id: string;                 // cuid()
  userId: string;
  vocabId: string;
  stability: number;          // default 0
  difficulty: number;         // default 0
  elapsedDays: number;        // default 0
  scheduledDays: number;      // default 0
  reps: number;               // default 0
  lapses: number;             // default 0
  fsrsState: number;          // default 0 (0: New, 1: Learning, 2: Review, 3: Relearning)
  dueDate: Date;              // default now()

  user: string;               // userId
  vocab: string;              // vocabId
  // @@unique([userId, vocabId])
}

// ---------------------------------------------------------------------------
// 4. CREEM PAYMENT, ENTITLEMENTS & MONTHLY NODE QUOTA
// ---------------------------------------------------------------------------

export interface SubscriptionEntitlement {
  id: string;                 // cuid()
  userId: string;             // @unique
  creemCustomerId?: string | null;
  creemSubscriptionId?: string | null; // @unique
  planCode: string;           // "pro_monthly_6nodes" | "pro_monthly_unlimited"
  status: SubscriptionStatus; // default ACTIVE
  monthlyNodeQuota: number;   // default 6 (-1 nếu unlimited)
  nodesUnlockedThisCycle: number; // default 0
  currentPeriodStart: Date;
  currentPeriodEnd: Date;
  updatedAt: Date;

  user: string;               // userId
}

export interface ArcPurchase {
  id: string;                 // cuid()
  userId: string;
  arcId: string;
  creemOrderId: string;       // @unique
  purchasedAt: Date;          // default now()

  user: string;               // userId
  arc: string;                // arcId
  // @@unique([userId, arcId])
}

export interface PaymentEvent {
  id: string;                 // @id (evt_... từ Creem, đảm bảo idempotency)
  eventType: string;          // checkout.completed | subscription.paid | subscription.canceled …
  payloadJson: Json;
  processedAt: Date;          // default now()
}

// ---------------------------------------------------------------------------
// Helper type: MapNode extension cho DB fields chưa có trong 03
// ---------------------------------------------------------------------------

export interface MapNodeDbFields {
  isPublished: boolean;       // default false
  releasePhase?: "v1.0" | "v1.1" | "v2.0" | null; // đồng bộ với 07_Master_Curriculum_Nodes_A1_to_C2.csv
}