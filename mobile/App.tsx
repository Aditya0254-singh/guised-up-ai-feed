import React from 'react';
import { SafeAreaView, StyleSheet, StatusBar } from 'react-native';
import FeedScreen from './src/screens/FeedScreen';

/**
 * Application root.
 *
 * This app intentionally contains a single screen (FeedScreen) — no
 * navigation library, no auth flow, no additional routes. Scope is
 * deliberately minimal per the current project phase.
 */
export default function App(): JSX.Element {
  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" />
      <FeedScreen />
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#FFFFFF',
  },
});