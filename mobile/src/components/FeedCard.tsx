import React from 'react';
import { View, Text, Image, StyleSheet } from 'react-native';
import { FeedPost, ReactionType } from '../types/feed';
import ReactionBar from './ReactionBar';

interface FeedCardProps {
  post: FeedPost;
  onReaction: (postId: string, reaction: ReactionType) => void;
}

/**
 * Renders a single feed post. Purely presentational — receives fully-
 * formed data via props and forwards reaction taps upward. Contains no
 * fetching, no formatting logic beyond simple display, and no state.
 */
export default function FeedCard({ post, onReaction }: FeedCardProps): JSX.Element {
  return (
    <View style={styles.card}>
      <View style={styles.header}>
        {post.author.avatarUrl ? (
          <Image source={{ uri: post.author.avatarUrl }} style={styles.avatar} />
        ) : (
          <View style={styles.avatarPlaceholder} />
        )}
        <Text style={styles.authorName}>{post.author.name}</Text>
      </View>

      <Text style={styles.content}>{post.content}</Text>

      <Text style={styles.meta}>
        {post.createdAt} · {post.interactionCount} interactions
      </Text>

      <ReactionBar onReaction={(reaction) => onReaction(post.id, reaction)} />
    </View>
  );
}

const styles = StyleSheet.create({
  card: {
    backgroundColor: '#FFFFFF',
    borderRadius: 12,
    padding: 16,
    marginHorizontal: 16,
    marginVertical: 8,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.05,
    shadowRadius: 4,
    elevation: 2,
  },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 10,
  },
  avatar: {
    width: 36,
    height: 36,
    borderRadius: 18,
    marginRight: 10,
  },
  avatarPlaceholder: {
    width: 36,
    height: 36,
    borderRadius: 18,
    marginRight: 10,
    backgroundColor: '#D8D8D8',
  },
  authorName: {
    fontSize: 15,
    fontWeight: '600',
    color: '#1A1A1A',
  },
  content: {
    fontSize: 15,
    color: '#2E2E2E',
    lineHeight: 20,
    marginBottom: 8,
  },
  meta: {
    fontSize: 12,
    color: '#8E8E93',
  },
});