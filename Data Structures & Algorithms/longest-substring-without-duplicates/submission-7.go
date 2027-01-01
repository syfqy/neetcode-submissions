func lengthOfLongestSubstring(s string) int {
	l, r := 0, 0
	window := make(map[byte]struct{})
	longest := 0

	for r < len(s) {
		c := s[r]
		if _, ok := window[c]; !ok {
			window[c] = struct{}{}
			longest = max(longest, len(window))
			r++
		} else {
			delete(window, s[l])
			l++
		}
	}
	return max(longest, len(window))
}
