import React from 'react';
import { View, ActivityIndicator, StyleSheet } from 'react-native';

interface LoadingFooterProps {
  visible: boolean;
}

/**
 * Simple loading indicator, shown at the bottom of the feed list (e.g.
 * while loading additional pages). Renders nothing when not visible,
 * rather than unmounting/remounting, to avoid layout jumps.
 */
export default function LoadingFooter({ visible }: LoadingFooterProps): JSX.Element | null {
  if (!visible) {
    return null;
  }

  return (
    <View style={styles.container}>
      <ActivityIndicator size="small" color="#8E8E93" />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    paddingVertical: 20,
    alignItems: 'center',
  },
});