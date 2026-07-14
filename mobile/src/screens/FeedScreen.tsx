import React, { useEffect } from 'react';
import { View, FlatList, Text, TouchableOpacity, RefreshControl, StyleSheet } from 'react-native';
import SearchBar from '../components/SearchBar';
import FeedCard from '../components/FeedCard';
import LoadingFooter from '../components/LoadingFooter';
import { useFeed } from '../hooks/useFeed';

const END_REACHED_THRESHOLD = 0.5;

/**
 * The single screen of this application.
 *
 * Purely declarative: composes SearchBar, FlatList (FeedCard rows),
 * LoadingFooter, empty state, and error state, wiring their props/
 * callbacks to useFeed. Contains no fetching, debouncing, or pagination
 * logic itself — all of that lives in useFeed.
 */
export default function FeedScreen(): JSX.Element {
  const {
    posts,
    loading,
    refreshing,
    isLoadingMore,
    error,
    searchQuery,
    setSearchQuery,
    loadFeed,
    loadMore,
    refreshFeed,
    reactToPost,
  } = useFeed();

  useEffect(() => {
    loadFeed();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const showEmptyState = !loading && !refreshing && !error && posts.length === 0;
  const showErrorState = !loading && !refreshing && !!error && posts.length === 0;

  return (
    <View style={styles.container}>
      <SearchBar value={searchQuery} onChangeText={setSearchQuery} />

      {error && posts.length > 0 ? (
        <Text style={styles.inlineErrorText}>{error}</Text>
      ) : null}

      {showErrorState ? (
        <View style={styles.centeredState}>
          <Text style={styles.errorTitle}>Something went wrong</Text>
          <Text style={styles.errorSubtitle}>{error}</Text>
          <TouchableOpacity style={styles.retryButton} onPress={loadFeed}>
            <Text style={styles.retryButtonText}>Retry</Text>
          </TouchableOpacity>
        </View>
      ) : showEmptyState ? (
        <View style={styles.centeredState}>
          <Text style={styles.emptyTitle}>No posts yet</Text>
          <Text style={styles.emptySubtitle}>
            {searchQuery.trim() !== ''
              ? 'No results match your search.'
              : 'Check back soon for new posts.'}
          </Text>
        </View>
      ) : (
        <FlatList
          data={posts}
          keyExtractor={(item) => item.id}
          renderItem={({ item }) => (
            <FeedCard post={item} onReaction={reactToPost} />
          )}
          onEndReached={loadMore}
          onEndReachedThreshold={END_REACHED_THRESHOLD}
          refreshControl={
            <RefreshControl refreshing={refreshing} onRefresh={refreshFeed} />
          }
          ListFooterComponent={<LoadingFooter visible={loading || isLoadingMore} />}
        />
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#F2F2F7',
  },
  inlineErrorText: {
    color: '#D32F2F',
    textAlign: 'center',
    marginVertical: 6,
    fontSize: 13,
  },
  centeredState: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    paddingHorizontal: 32,
  },
  errorTitle: {
    fontSize: 17,
    fontWeight: '600',
    color: '#1A1A1A',
    marginBottom: 6,
  },
  errorSubtitle: {
    fontSize: 14,
    color: '#8E8E93',
    textAlign: 'center',
    marginBottom: 16,
  },
  retryButton: {
    backgroundColor: '#1A1A1A',
    borderRadius: 8,
    paddingVertical: 10,
    paddingHorizontal: 24,
  },
  retryButtonText: {
    color: '#FFFFFF',
    fontSize: 15,
    fontWeight: '600',
  },
  emptyTitle: {
    fontSize: 17,
    fontWeight: '600',
    color: '#1A1A1A',
    marginBottom: 6,
  },
  emptySubtitle: {
    fontSize: 14,
    color: '#8E8E93',
    textAlign: 'center',
  },
});