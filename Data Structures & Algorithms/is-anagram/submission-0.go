func isAnagram(s string, t string) bool {
	if len(s) != len(t) {
		return false
	}

	sMap := make(map[byte]int)
	tMap := make(map[byte]int)
	for i, _ := range s {
		sc := s[i]
		tc := t[i]
		sMap[sc]++
		tMap[tc]++
	}

	for sc, sCount := range sMap {
		if sCount != tMap[sc] {
			return false
		}
	}
	return true
}
