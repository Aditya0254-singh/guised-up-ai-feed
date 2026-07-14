import React from 'react';
import { TextInput, StyleSheet } from 'react-native';

interface SearchBarProps {
  value: string;
  onChangeText: (text: string) => void;
  placeholder?: string;
}

/**
 * Purely presentational search input.
 *
 * Has no knowledge of what happens with the text it captures — the parent
 * screen owns that behavior (e.g. debouncing, triggering a search call).
 */
export default function SearchBar({
  value,
  onChangeText,
  placeholder = 'Search posts...',
}: SearchBarProps): JSX.Element {
  return (
    <TextInput
      style={styles.input}
      value={value}
      onChangeText={onChangeText}
      placeholder={placeholder}
      placeholderTextColor="#8E8E93"
      autoCorrect={false}
      autoCapitalize="none"
    />
  );
}

const styles = StyleSheet.create({
  input: {
    height: 44,
    borderRadius: 10,
    borderWidth: 1,
    borderColor: '#E0E0E0',
    paddingHorizontal: 14,
    fontSize: 16,
    marginHorizontal: 16,
    marginVertical: 8,
    backgroundColor: '#F7F7F7',
  },
});