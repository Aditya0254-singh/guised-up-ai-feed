/**
 * Domain types for the feed feature.
 */

export interface Author {
  id: string;
  name: string;
  avatarUrl: string | null;
}

export interface FeedPost {
  id: string;
  content: string;
  createdAt: string;
  interactionCount: number;
  author: Author;
}

/**
 * Supported reaction types, mirroring the backend's interaction types
 * where applicable (REACTION covers 👍/❤️; 💬 maps conceptually to REPLY
 * on the backend, though this app does not yet implement replying).
 */
export type ReactionType = 'like' | 'love' | 'comment';