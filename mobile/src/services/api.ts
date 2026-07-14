import { FeedPost, ReactionType } from '../types/feed';
import { API_BASE_URL, DEFAULT_TIMEOUT } from '../constants/config';

/**
 * Networking layer for the feed feature.
 *
 * This is the only module in the app that knows about HTTP details (URLs,
 * headers, timeouts, response shapes). Hooks call these methods and never
 * touch fetch() directly.
 */

/**
 * Raw shapes returned by Laravel's API Resources. Kept local to this file
 * since they represent wire format, not app-level domain types.
 */
interface ApiAuthor {
  id: number;
  name: string;
  avatar_url: string | null;
}

interface ApiPost {
  id: number;
  content: string;
  image_url: string | null;
  created_at: string;
  author: ApiAuthor;
  interaction_count: number;
}

interface ApiFeedResponse {
  data: ApiPost[];
}

/**
 * Maps a ReactionType to the backend's Interaction::TYPES string.
 *
 * 'like' and 'love' both represent a REACTION on the backend (the backend
 * does not distinguish reaction sub-types); 'comment' maps to REPLY.
 */
function mapReactionToInteractionType(reaction: ReactionType): string {
  switch (reaction) {
    case 'like':
    case 'love':
      return 'REACTION';
    case 'comment':
      return 'REPLY';
    default:
      return 'REACTION';
  }
}

/**
 * Converts a raw API post into the app's domain FeedPost shape.
 */
function mapApiPostToFeedPost(apiPost: ApiPost): FeedPost {
  return {
    id: String(apiPost.id),
    content: apiPost.content,
    createdAt: apiPost.created_at,
    interactionCount: apiPost.interaction_count,
    author: {
      id: String(apiPost.author.id),
      name: apiPost.author.name,
      avatarUrl: apiPost.author.avatar_url,
    },
  };
}

/**
 * Builds default request headers.
 *
 * TODO(auth-phase): Inject the Sanctum bearer token here once auth is
 * implemented, e.g. `Authorization: Bearer ${token}`. Requires a token
 * storage/retrieval mechanism (e.g. AsyncStorage or a auth context) that
 * does not exist yet in this app.
 */
function buildHeaders(): HeadersInit {
  return {
    'Content-Type': 'application/json',
    Accept: 'application/json',
    // TODO(auth-phase): Authorization: `Bearer ${token}`,
  };
}

/**
 * Wraps fetch with a timeout, since the Fetch API has no built-in timeout
 * support.
 */
async function fetchWithTimeout(
  url: string,
  options: RequestInit,
  timeout: number = DEFAULT_TIMEOUT,
): Promise<Response> {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);

  try {
    const response = await fetch(url, { ...options, signal: controller.signal });
    return response;
  } finally {
    clearTimeout(timeoutId);
  }
}

/**
 * Fetch a page of the feed.
 */
export async function getFeed(page: number): Promise<FeedPost[]> {
  const url = `${API_BASE_URL}/api/feed?page=${page}`;

  let response: Response;
  try {
    response = await fetchWithTimeout(url, {
      method: 'GET',
      headers: buildHeaders(),
    });
  } catch (err) {
    throw new Error('Network error while loading the feed. Please check your connection.');
  }

  if (!response.ok) {
    throw new Error(`Failed to load feed (status ${response.status}).`);
  }

  let body: ApiFeedResponse;
  try {
    body = await response.json();
  } catch (err) {
    throw new Error('Received an unexpected response while loading the feed.');
  }

  return body.data.map(mapApiPostToFeedPost);
}

/**
 * Search posts by query string.
 */
export async function searchPosts(query: string): Promise<FeedPost[]> {
  const url = `${API_BASE_URL}/api/search?query=${encodeURIComponent(query)}`;

  let response: Response;
  try {
    response = await fetchWithTimeout(url, {
      method: 'GET',
      headers: buildHeaders(),
    });
  } catch (err) {
    throw new Error('Network error while searching. Please check your connection.');
  }

  if (!response.ok) {
    throw new Error(`Search failed (status ${response.status}).`);
  }

  let body: ApiFeedResponse;
  try {
    body = await response.json();
  } catch (err) {
    throw new Error('Received an unexpected response while searching.');
  }

  return body.data.map(mapApiPostToFeedPost);
}

/**
 * Send a reaction for a given post.
 */
export async function reactToPost(postId: string, reaction: ReactionType): Promise<void> {
  const url = `${API_BASE_URL}/api/interactions`;

  let response: Response;
  try {
    response = await fetchWithTimeout(url, {
      method: 'POST',
      headers: buildHeaders(),
      body: JSON.stringify({
        post_id: Number(postId),
        interaction_type: mapReactionToInteractionType(reaction),
      }),
    });
  } catch (err) {
    throw new Error('Network error while sending your reaction.');
  }

  if (!response.ok) {
    throw new Error(`Failed to record reaction (status ${response.status}).`);
  }
}