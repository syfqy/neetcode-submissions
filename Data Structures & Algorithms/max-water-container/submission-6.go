func maxArea(heights []int) int {
	l, r := 0, len(heights)-1
	ma := 0

	for l < r {
		w := r - l
		area := min(heights[l], heights[r]) * w
		ma = max(ma, area)
		if heights[l] < heights[r] {
			l++
		} else {
			r--
		}
	}
	return ma
}
