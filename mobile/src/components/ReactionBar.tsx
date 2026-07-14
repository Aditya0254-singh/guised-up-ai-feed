import React from 'react';
import { View, TouchableOpacity, Text, StyleSheet } from 'react-native';
import { ReactionType } from '../types/feed';

interface ReactionBarProps {
  onReaction: (reaction: ReactionType) => void;
}

/**
 * Displays reaction buttons (👍 ❤️ 💬) and calls back to the parent when
 * tapped. Has no knowledge of API calls, post state, or interaction
 * counts — purely an input surface.
 */
export default function ReactionBar({ onReaction }: ReactionBarProps): JSX.Element {
  return (
    <View style={styles.container}>
      <TouchableOpacity
        style={styles.button}
        onPress={() => onReaction('like')}
        accessibilityLabel="Like"
      >
        <Text style={styles.emoji}>👍</Text>
      </TouchableOpacity>

      <TouchableOpacity
        style={styles.button}
        onPress={() => onReaction('love')}
        accessibilityLabel="Love"
      >
        <Text style={styles.emoji}>❤️</Text>
      </TouchableOpacity>

      <TouchableOpacity
        style={styles.button}
        onPress={() => onReaction('comment')}
        accessibilityLabel="Comment"
      >
        <Text style={styles.emoji}>💬</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flexDirection: 'row',
    marginTop: 10,
  },
  button: {
    marginRight: 20,
    padding: 4,
  },
  emoji: {
    fontSize: 20,
  },
});