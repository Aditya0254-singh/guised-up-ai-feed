import { useState, useCallback, useRef, useEffect } from 'react';
import { FeedPost, ReactionType } from '../types/feed';
import { getFeed, searchPosts as apiSearchPosts, reactToPost as apiReactToPost } from '../services/api';

const SEARCH_DEBOUNCE_MS = 400;

interface UseFeedResult {
  posts: FeedPost[];
  loading: boolean;
  refreshing: boolean;
  isLoadingMore: boolean;
  error: string | null;
  searchQuery: string;
  hasMore: boolean;
  setSearchQuery: (query: string) => void;
  loadFeed: () => Promise<void>;
  loadMore: () => Promise<void>;
  refreshFeed: () => Promise<void>;
  reactToPost: (postId: string, reaction: ReactionType) => Promise<void>;
}

/**
 * Owns all state and behavior for the feed screen: post list, pagination,
 * loading/refreshing/error status, search query (debounced), and
 * reactions. FeedScreen should only wire this hook's values/callbacks to
 * UI — it should contain no branching logic about *when* to fetch.
 */
export function useFeed(): UseFeedResult {
  const [posts, setPosts] = useState<FeedPost[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [refreshing, setRefreshing] = useState<boolean>(false);
  const [isLoadingMore, setIsLoadingMore] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [searchQuery, setSearchQueryState] = useState<string>('');
  const [page, setPage] = useState<number>(1);
  const [hasMore, setHasMore] = useState<boolean>(true);

  // Tracks the active search query so async responses can be discarded if
  // a newer search has since started (avoids stale results overwriting
  // fresh ones when requests resolve out of order).
  const activeQueryRef = useRef<string>('');
  const debounceTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);

  /**
   * Load the first page of the normal (non-search) feed.
   */
  const loadFeed = useCallback(async (): Promise<void> => {
    setLoading(true);
    setError(null);
    activeQueryRef.current = '';

    try {
      const results = await getFeed(1);
      setPosts(results);
      setPage(1);
      setHasMore(results.length > 0);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load feed.');
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * Load the next page and append it to the current post list.
   *
   * No-ops if already loading more, or if a previous page indicated there
   * are no further results, or while a search is active (pagination only
   * applies to the normal feed in this phase).
   */
  const loadMore = useCallback(async (): Promise<void> => {
    if (isLoadingMore || !hasMore || activeQueryRef.current !== '') {
      return;
    }

    setIsLoadingMore(true);

    try {
      const nextPage = page + 1;
      const results = await getFeed(nextPage);
      setPosts((current) => [...current, ...results]);
      setPage(nextPage);
      setHasMore(results.length > 0);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load more posts.');
    } finally {
      setIsLoadingMore(false);
    }
  }, [page, hasMore, isLoadingMore]);

  /**
   * Refresh the feed from the top (pull-to-refresh). Resets pagination.
   */
  const refreshFeed = useCallback(async (): Promise<void> => {
    setRefreshing(true);
    setError(null);
    activeQueryRef.current = '';

    try {
      const results = await getFeed(1);
      setPosts(results);
      setPage(1);
      setHasMore(results.length > 0);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to refresh feed.');
    } finally {
      setRefreshing(false);
    }
  }, []);

  /**
   * Execute a search for the given query and replace the post list with
   * results. Guards against stale responses using activeQueryRef.
   */
  const executeSearch = useCallback(async (query: string): Promise<void> => {
    activeQueryRef.current = query;
    setLoading(true);
    setError(null);

    try {
      const results = await apiSearchPosts(query);

      // Discard this response if a newer search/query has started since.
      if (activeQueryRef.current !== query) {
        return;
      }

      setPosts(results);
      setHasMore(false); // Search results are not paginated in this phase.
    } catch (err) {
      if (activeQueryRef.current === query) {
        setError(err instanceof Error ? err.message : 'Failed to search posts.');
      }
    } finally {
      if (activeQueryRef.current === query) {
        setLoading(false);
      }
    }
  }, []);

  /**
   * Public setter for the search query. Debounces the actual network
   * request so rapid typing doesn't fire a request per keystroke. When
   * the query is cleared, immediately returns to the normal feed instead
   * of issuing an empty-string search request.
   */
  const setSearchQuery = useCallback(
    (query: string): void => {
      setSearchQueryState(query);

      if (debounceTimerRef.current) {
        clearTimeout(debounceTimerRef.current);
      }

      const trimmed = query.trim();

      if (trimmed === '') {
        activeQueryRef.current = '';
        loadFeed();
        return;
      }

      debounceTimerRef.current = setTimeout(() => {
        executeSearch(trimmed);
      }, SEARCH_DEBOUNCE_MS);
    },
    [executeSearch, loadFeed],
  );

  /**
   * Record a reaction for a post. Errors are surfaced via `error` but do
   * not clear the current post list, since a failed reaction shouldn't
   * disrupt what's already on screen.
   */
  const reactToPost = useCallback(async (postId: string, reaction: ReactionType): Promise<void> => {
    try {
      await apiReactToPost(postId, reaction);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to record reaction.');
    }
  }, []);

  // Clean up any pending debounce timer on unmount.
  useEffect(() => {
    return () => {
      if (debounceTimerRef.current) {
        clearTimeout(debounceTimerRef.current);
      }
    };
  }, []);

  return {
    posts,
    loading,
    refreshing,
    isLoadingMore,
    error,
    searchQuery,
    hasMore,
    setSearchQuery,
    loadFeed,
    loadMore,
    refreshFeed,
    reactToPost,
  };
}