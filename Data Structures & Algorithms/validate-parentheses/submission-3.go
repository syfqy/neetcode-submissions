func isValid(s string) bool {
	pMap := map[rune]rune {
		')': '(',
		']': '[',
		'}': '{',
	}

	var stack []rune
	for _, r := range s {
		opening, ok := pMap[r]
		// if open p, push to stack
		if !ok {
			stack = append(stack, r)
			continue
		}
		// if close p, check top for matching open p
		if len(stack) > 0 && opening == stack[len(stack)-1] {
			// pop stack
			stack = stack[:len(stack)-1]
			continue
		}
		// close p, but top is non matching
		return false
	}
	return len(stack) == 0
}